"""
preprocessor.py -- IPL Data Cleaning and Standardization Pipeline
=================================================================
Implements Functional Requirements FR-1.1 to FR-1.5:
  - Dataset validation and missing value treatment
  - Standardization of team names and venue variants
  - Chronological ordering to support leakage-free feature engineering
"""

import os
import pandas as pd
import numpy as np
from src.team_profiles import TEAM_NAME_STANDARDIZATION

REQUIRED_COLUMNS = [
    'team1', 'team2', 'match_date', 'toss_winner', 'toss_decision',
    'winner', 'venue', 'season'
]

VENUE_STANDARDIZATION = {
    'M Chinnaswamy Stadium': 'M Chinnaswamy Stadium, Bengaluru',
    'M.Chinnaswamy Stadium': 'M Chinnaswamy Stadium, Bengaluru',
    'M Chinnaswamy Stadium, Bengaluru': 'M Chinnaswamy Stadium, Bengaluru',
    'Feroz Shah Kotla': 'Arun Jaitley Stadium, Delhi',
    'Arun Jaitley Stadium': 'Arun Jaitley Stadium, Delhi',
    'Arun Jaitley Stadium, Delhi': 'Arun Jaitley Stadium, Delhi',
    'Punjab Cricket Association Stadium, Mohali': 'Punjab Cricket Association IS Bindra Stadium, Mohali',
    'Punjab Cricket Association IS Bindra Stadium, Mohali': 'Punjab Cricket Association IS Bindra Stadium, Mohali',
    'Punjab Cricket Association IS Bindra Stadium, Mohali, Chandigarh': 'Punjab Cricket Association IS Bindra Stadium, Mohali',
    'Punjab Cricket Association IS Bindra Stadium, Chandigarh': 'Punjab Cricket Association IS Bindra Stadium, Mohali',
    'MA Chidambaram Stadium, Chepauk': 'MA Chidambaram Stadium, Chepauk, Chennai',
    'MA Chidambaram Stadium, Chepauk, Chennai': 'MA Chidambaram Stadium, Chepauk, Chennai',
    'MA Chidambaram Stadium': 'MA Chidambaram Stadium, Chepauk, Chennai',
    'Wankhede Stadium': 'Wankhede Stadium, Mumbai',
    'Wankhede Stadium, Mumbai': 'Wankhede Stadium, Mumbai',
    'Eden Gardens': 'Eden Gardens, Kolkata',
    'Eden Gardens, Kolkata': 'Eden Gardens, Kolkata',
    'Rajiv Gandhi International Stadium, Uppal': 'Rajiv Gandhi International Stadium, Hyderabad',
    'Rajiv Gandhi International Stadium, Uppal, Hyderabad': 'Rajiv Gandhi International Stadium, Hyderabad',
    'Rajiv Gandhi International Stadium': 'Rajiv Gandhi International Stadium, Hyderabad',
    'Sawai Mansingh Stadium': 'Sawai Mansingh Stadium, Jaipur',
    'Sawai Mansingh Stadium, Jaipur': 'Sawai Mansingh Stadium, Jaipur',
    'Dr DY Patil Sports Academy': 'Dr DY Patil Sports Academy, Mumbai',
    'Dr DY Patil Sports Academy, Mumbai': 'Dr DY Patil Sports Academy, Mumbai',
    'Dr DY Patil Sports Academy, Navi Mumbai': 'Dr DY Patil Sports Academy, Mumbai',
    'Narendra Modi Stadium, Ahmedabad': 'Narendra Modi Stadium, Ahmedabad',
    'Sardar Patel Stadium, Motera': 'Narendra Modi Stadium, Ahmedabad',
    'Bharat Ratna Shri Atal Bihari Vajpayee Ekana Cricket Stadium, Lucknow': 'BRSABV Ekana Cricket Stadium, Lucknow',
    'Maharashtra Cricket Association Stadium': 'Maharashtra Cricket Association Stadium, Pune',
    'Maharashtra Cricket Association Stadium, Pune': 'Maharashtra Cricket Association Stadium, Pune',
    'Subrata Roy Sahara Stadium, Pune': 'Maharashtra Cricket Association Stadium, Pune',
    'Subrata Roy Sahara Stadium': 'Maharashtra Cricket Association Stadium, Pune',
    'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium': 'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium, Visakhapatnam',
    'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium, Visakhapatnam': 'Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium, Visakhapatnam',
    'Dubai International Cricket Stadium': 'Dubai International Cricket Stadium, Dubai',
    'Sharjah Cricket Stadium': 'Sharjah Cricket Stadium, Sharjah',
    'Sheikh Zayed Stadium': 'Zayed Cricket Stadium, Abu Dhabi',
    'Zayed Cricket Stadium, Abu Dhabi': 'Zayed Cricket Stadium, Abu Dhabi',
    'Himachal Pradesh Cricket Association Stadium': 'HPCA Stadium, Dharamsala',
    'Himachal Pradesh Cricket Association Stadium, Dharamsala': 'HPCA Stadium, Dharamsala',
    'Barsapara Cricket Stadium, Guwahati': 'Barsapara Cricket Stadium, Guwahati',
    'Maharaja Yadavindra Singh International Cricket Stadium, Mullanpur': 'Maharaja Yadavindra Singh Stadium, Mullanpur',
    'Maharaja Yadavindra Singh International Cricket Stadium, New Chandigarh': 'Maharaja Yadavindra Singh Stadium, Mullanpur',
    'Brabourne Stadium': 'Brabourne Stadium, Mumbai',
    'Brabourne Stadium, Mumbai': 'Brabourne Stadium, Mumbai',
}

def clean_and_preprocess_data(csv_path="data/ipl_matches_2008_2025.csv"):
    """
    Loads raw CSV, performs schema validation, drops invalid/abandoned matches,
    standardizes franchise and venue names, converts dates, and orders chronologically.
    Returns cleaned pandas DataFrame.
    """
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Match CSV not found at {csv_path}")

    df = pd.read_csv(csv_path)

    # FR-1.1: Schema Validation
    missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Dataset missing required columns: {missing_cols}")

    # FR-1.3: Deduplication
    initial_len = len(df)
    df = df.drop_duplicates()
    
    # FR-1.4: Filter out invalid outcome records (no result / abandoned)
    # Binary classification target strictly requires a designated winner
    df = df[df['winner'].notna()]
    df = df[df['result'] != 'no result']
    df = df[df['result'] != 'abandoned']

    # Convert match_date to datetime and sort chronologically (Anti-leakage requirement)
    df['match_date'] = pd.to_datetime(df['match_date'], errors='coerce')
    df = df.dropna(subset=['match_date'])
    df = df.sort_values('match_date').reset_index(drop=True)

    # FR-1.5: Team Name Standardization
    df['team1'] = df['team1'].map(lambda x: TEAM_NAME_STANDARDIZATION.get(x, x))
    df['team2'] = df['team2'].map(lambda x: TEAM_NAME_STANDARDIZATION.get(x, x))
    df['toss_winner'] = df['toss_winner'].map(lambda x: TEAM_NAME_STANDARDIZATION.get(x, x))
    df['winner'] = df['winner'].map(lambda x: TEAM_NAME_STANDARDIZATION.get(x, x))

    # Venue Standardization
    df['venue'] = df['venue'].map(lambda v: VENUE_STANDARDIZATION.get(v.strip(), v.strip()) if isinstance(v, str) else v)

    # Filter any row where winner is not in [team1, team2] (data hygiene)
    valid_winner_mask = (df['winner'] == df['team1']) | (df['winner'] == df['team2'])
    df = df[valid_winner_mask].reset_index(drop=True)

    # Target variable: 1 if Team 1 wins, 0 if Team 2 wins (SRS Section 8.3)
    df['target'] = (df['winner'] == df['team1']).astype(int)

    return df

if __name__ == "__main__":
    df = clean_and_preprocess_data()
    print(f"Data cleaned successfully: {len(df)} matches retained.")
    print(f"Team 1 win rate: {df['target'].mean():.3f}")
    print("Unique Teams:", sorted(df['team1'].unique()))
