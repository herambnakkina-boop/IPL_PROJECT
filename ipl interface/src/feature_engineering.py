"""
feature_engineering.py -- Anti-Leakage Chronological Feature Engineering
========================================================================
Implements Functional Requirement FR-2.1:
  - Generates pre-match features strictly using matches prior to the current match.
  - Zero post-match information (winner, scores, margins, POTM) used as input.
  - Generates team historical win rates, H2H, recent form, venue performance, and toss dynamics.
"""

import pandas as pd
import numpy as np

def build_chronological_features(df):
    """
    Takes cleaned DataFrame sorted by match_date.
    Computes expanding pre-match features chronologically so that match i
    only receives information known strictly prior to match i.
    """
    records = []
    
    # Track historical state incrementally
    team_history = {}  # team -> list of bool (True=won, False=lost)
    h2h_history = {}   # (tA, tB) -> {tA: wins, tB: wins, total: count}
    venue_history = {} # venue -> {'bat_first_wins': count, 'chase_wins': count, 'team_records': {team: [won...]}}

    for idx, row in df.iterrows():
        t1 = row['team1']
        t2 = row['team2']
        venue = row['venue']
        toss_winner = row['toss_winner']
        toss_decision = row['toss_decision']
        winner = row['winner']
        result = row['result']

        # 1. Team 1 Prior Overall Win Rate
        t1_prior = team_history.get(t1, [])
        t1_win_rate = np.mean(t1_prior) if len(t1_prior) > 0 else 0.5
        t1_matches = len(t1_prior)

        # 2. Team 2 Prior Overall Win Rate
        t2_prior = team_history.get(t2, [])
        t2_win_rate = np.mean(t2_prior) if len(t2_prior) > 0 else 0.5
        t2_matches = len(t2_prior)

        win_rate_diff = t1_win_rate - t2_win_rate

        # 3. Head to Head Prior Performance
        pair_key = tuple(sorted([t1, t2]))
        h2h_data = h2h_history.get(pair_key, {t1: 0, t2: 0, 'total': 0})
        if h2h_data['total'] > 0:
            h2h_t1_rate = h2h_data.get(t1, 0) / h2h_data['total']
        else:
            h2h_t1_rate = 0.5 # Neutral prior
        h2h_total = h2h_data['total']

        # 4. Recent Form (Last 5 matches)
        t1_form_5 = np.mean(t1_prior[-5:]) if len(t1_prior) > 0 else 0.5
        t2_form_5 = np.mean(t2_prior[-5:]) if len(t2_prior) > 0 else 0.5
        form_diff = t1_form_5 - t2_form_5

        # 5. Venue Specific Prior Performance
        ven_data = venue_history.get(venue, {'bat_first_wins': 0, 'chase_wins': 0, 'total': 0, 'teams': {}})
        t1_ven_prior = ven_data['teams'].get(t1, [])
        t2_ven_prior = ven_data['teams'].get(t2, [])

        t1_venue_wr = np.mean(t1_ven_prior) if len(t1_ven_prior) > 0 else t1_win_rate
        t2_venue_wr = np.mean(t2_ven_prior) if len(t2_ven_prior) > 0 else t2_win_rate
        venue_wr_diff = t1_venue_wr - t2_venue_wr

        # 6. Venue Chasing Bias
        if ven_data['total'] > 0:
            venue_chase_rate = ven_data['chase_wins'] / ven_data['total']
        else:
            venue_chase_rate = 0.5

        # 7. Toss Features
        toss_winner_is_team1 = 1.0 if toss_winner == t1 else 0.0
        toss_decision_bat = 1.0 if str(toss_decision).lower() == 'bat' else 0.0

        feat_row = {
            'match_index': idx,
            'match_date': row['match_date'],
            'season': row['season'],
            'team1': t1,
            'team2': t2,
            'venue': venue,
            't1_win_rate': t1_win_rate,
            't2_win_rate': t2_win_rate,
            'win_rate_diff': win_rate_diff,
            't1_matches_prior': t1_matches,
            't2_matches_prior': t2_matches,
            'h2h_t1_win_rate': h2h_t1_rate,
            'h2h_total_matches': h2h_total,
            't1_form_5': t1_form_5,
            't2_form_5': t2_form_5,
            'form_diff': form_diff,
            't1_venue_wr': t1_venue_wr,
            't2_venue_wr': t2_venue_wr,
            'venue_wr_diff': venue_wr_diff,
            'venue_chase_rate': venue_chase_rate,
            'toss_winner_is_team1': toss_winner_is_team1,
            'toss_decision_bat': toss_decision_bat,
            'target': row['target']  # 1 if team1 wins, 0 if team2 wins
        }
        records.append(feat_row)

        # AFTER recording pre-match features, UPDATE history with match outcome!
        # This guarantees 100% temporal anti-leakage.
        t1_won = (winner == t1)
        t2_won = (winner == t2)

        # Update team records
        if t1 not in team_history: team_history[t1] = []
        if t2 not in team_history: team_history[t2] = []
        team_history[t1].append(t1_won)
        team_history[t2].append(t2_won)

        # Update H2H
        if pair_key not in h2h_history:
            h2h_history[pair_key] = {t1: 0, t2: 0, 'total': 0}
        h2h_history[pair_key]['total'] += 1
        if t1_won:
            h2h_history[pair_key][t1] = h2h_data.get(t1, 0) + 1
        elif t2_won:
            h2h_history[pair_key][t2] = h2h_data.get(t2, 0) + 1

        # Update venue records
        if venue not in venue_history:
            venue_history[venue] = {'bat_first_wins': 0, 'chase_wins': 0, 'total': 0, 'teams': {}}
        ven_entry = venue_history[venue]
        ven_entry['total'] += 1
        if result == 'runs':
            ven_entry['bat_first_wins'] += 1
        elif result == 'wickets':
            ven_entry['chase_wins'] += 1
        
        if t1 not in ven_entry['teams']: ven_entry['teams'][t1] = []
        if t2 not in ven_entry['teams']: ven_entry['teams'][t2] = []
        ven_entry['teams'][t1].append(t1_won)
        ven_entry['teams'][t2].append(t2_won)

    feature_df = pd.DataFrame(records)
    return feature_df, {
        'team_history': team_history,
        'h2h_history': h2h_history,
        'venue_history': venue_history
    }

FEATURE_COLUMNS = [
    'win_rate_diff',
    't1_win_rate',
    't2_win_rate',
    'h2h_t1_win_rate',
    'form_diff',
    't1_form_5',
    't2_form_5',
    'venue_wr_diff',
    't1_venue_wr',
    't2_venue_wr',
    'venue_chase_rate',
    'toss_winner_is_team1',
    'toss_decision_bat'
]
