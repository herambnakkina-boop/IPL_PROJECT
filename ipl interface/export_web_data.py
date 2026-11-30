"""
export_web_data.py -- Exports pre-aggregated IPL dataset & predictions to JSON for Web UI
=======================================================================================
"""

import json
import joblib
import numpy as np
import pandas as pd
from src.team_profiles import TEAM_PROFILES, TEAM_NAME_STANDARDIZATION, ACTIVE_TEAMS
from src.prediction_engine import IPLPredictionEngine

engine = IPLPredictionEngine()
df = engine.clean_matches

# 1. Team Head-to-Head Matrix
h2h_matrix = {}
teams = sorted(list(set(df['team1']).union(set(df['team2']))))

for t1 in teams:
    h2h_matrix[t1] = {}
    for t2 in teams:
        if t1 == t2:
            continue
        matches = df[((df['team1'] == t1) & (df['team2'] == t2)) | ((df['team1'] == t2) & (df['team2'] == t1))]
        total = len(matches)
        t1_wins = int((matches['winner'] == t1).sum())
        t2_wins = int((matches['winner'] == t2).sum())
        h2h_matrix[t1][t2] = {
            'total': total,
            't1_wins': t1_wins,
            't2_wins': t2_wins,
            't1_win_pct': round((t1_wins / total) * 100, 1) if total > 0 else 50.0
        }

# 2. Venue Stats
venues_data = {}
for venue, group in df.groupby('venue'):
    total_m = len(group)
    bat_first = int((group['result'] == 'runs').sum())
    chase = int((group['result'] == 'wickets').sum())
    
    # Team win rates at this venue
    team_wrs = {}
    for team in teams:
        team_m = group[(group['team1'] == team) | (group['team2'] == team)]
        if len(team_m) > 0:
            team_wins = int((team_m['winner'] == team).sum())
            team_wrs[team] = {
                'played': len(team_m),
                'won': team_wins,
                'win_pct': round((team_wins / len(team_m)) * 100, 1)
            }
            
    venues_data[venue] = {
        'total_matches': total_m,
        'bat_first_wins': bat_first,
        'chase_wins': chase,
        'bat_first_pct': round((bat_first / total_m) * 100, 1) if total_m > 0 else 50.0,
        'chase_pct': round((chase / total_m) * 100, 1) if total_m > 0 else 50.0,
        'team_records': team_wrs
    }

# 3. Overall Franchise Stats
team_stats = {}
for team in teams:
    m = df[(df['team1'] == team) | (df['team2'] == team)]
    wins = int((df['winner'] == team).sum())
    total = len(m)
    team_stats[team] = {
        'total_matches': total,
        'wins': wins,
        'win_pct': round((wins / total) * 100, 1) if total > 0 else 0.0,
        'profile': TEAM_PROFILES.get(team, {})
    }

# 4. Model Evaluation Table
eval_table = engine.get_evaluation_table().to_dict(orient='records')

# 5. Feature Importances
feature_importances = engine.get_feature_importances('Logistic Regression')

output_data = {
    'active_teams': ACTIVE_TEAMS,
    'all_teams': teams,
    'venues': sorted(list(venues_data.keys())),
    'team_profiles': TEAM_PROFILES,
    'team_stats': team_stats,
    'h2h_matrix': h2h_matrix,
    'venues_data': venues_data,
    'model_evaluation': eval_table,
    'feature_importances': feature_importances,
    'total_dataset_matches': len(df)
}

with open('web_data.json', 'w', encoding='utf-8') as f:
    json.dump(output_data, f, indent=2)

print(f"Exported web_data.json successfully! Total matches: {len(df)}")
