"""
prediction_engine.py -- Pre-Match Win Probability & Insights Engine
===================================================================
Implements Functional Requirements FR-4.1 to FR-4.4:
  - Accepts Team 1, Team 2, Venue, Season, Toss Winner, and Toss Decision
  - Computes pre-match features using historical records
  - Generates win probabilities and predicted winner
  - Extracts Head-to-Head, Venue, and Toss Insights
  - Computes Explainability / Factor Attribution
"""

import os
import joblib
import numpy as np
import pandas as pd
from src.team_profiles import get_team_profile, TEAM_NAME_STANDARDIZATION
from src.feature_engineering import FEATURE_COLUMNS

MODEL_DIR = "models"

class IPLPredictionEngine:
    def __init__(self):
        self.models = joblib.load(os.path.join(MODEL_DIR, "all_models.joblib"))
        self.best_model = joblib.load(os.path.join(MODEL_DIR, "best_model.joblib"))
        self.historical_state = joblib.load(os.path.join(MODEL_DIR, "historical_state.joblib"))
        self.clean_matches = joblib.load(os.path.join(MODEL_DIR, "clean_matches.joblib"))
        self.eval_df = joblib.load(os.path.join(MODEL_DIR, "evaluation_metrics.joblib"))
        self.feature_importances = joblib.load(os.path.join(MODEL_DIR, "feature_importances.joblib"))

    def predict(self, team1, team2, venue, season=18, toss_winner=None, toss_decision="field", model_choice="Logistic Regression"):
        """
        Executes pre-match win probability calculation and generates supporting insights.
        """
        t1 = TEAM_NAME_STANDARDIZATION.get(team1, team1)
        t2 = TEAM_NAME_STANDARDIZATION.get(team2, team2)

        if toss_winner is None or toss_winner not in [t1, t2]:
            toss_winner = t1

        toss_winner = TEAM_NAME_STANDARDIZATION.get(toss_winner, toss_winner)
        toss_decision = str(toss_decision).lower().strip()

        # 1. Team Historical Win Rates
        th = self.historical_state['team_history']
        t1_prior = th.get(t1, [])
        t2_prior = th.get(t2, [])

        t1_wr = float(np.mean(t1_prior)) if len(t1_prior) > 0 else 0.50
        t2_wr = float(np.mean(t2_prior)) if len(t2_prior) > 0 else 0.50
        win_rate_diff = t1_wr - t2_wr

        # 2. Head to Head Record
        pair_key = tuple(sorted([t1, t2]))
        h2h_data = self.historical_state['h2h_history'].get(pair_key, {t1: 0, t2: 0, 'total': 0})
        h2h_total = h2h_data.get('total', 0)
        t1_h2h_wins = h2h_data.get(t1, 0)
        t2_h2h_wins = h2h_data.get(t2, 0)

        if h2h_total > 0:
            h2h_t1_rate = t1_h2h_wins / h2h_total
        else:
            h2h_t1_rate = 0.50

        # Recent 5 encounters
        h2h_matches = self.clean_matches[
            ((self.clean_matches['team1'] == t1) & (self.clean_matches['team2'] == t2)) |
            ((self.clean_matches['team1'] == t2) & (self.clean_matches['team2'] == t1))
        ].tail(5)

        recent_encounters = []
        for _, m in h2h_matches.iterrows():
            recent_encounters.append({
                'date': m['match_date'].strftime('%d %b %Y'),
                'winner': m['winner'],
                'margin': f"{int(m['result_margin'])} {m['result']}" if pd.notna(m['result_margin']) else m['result'],
                'venue': m['venue'],
                'potm': m.get('player_of_match', 'N/A')
            })

        # 3. Recent Form (Last 5 overall matches)
        t1_form_5 = float(np.mean(t1_prior[-5:])) if len(t1_prior) > 0 else 0.50
        t2_form_5 = float(np.mean(t2_prior[-5:])) if len(t2_prior) > 0 else 0.50
        form_diff = t1_form_5 - t2_form_5

        # 4. Venue Analytics
        vh = self.historical_state['venue_history']
        ven_data = vh.get(venue, {'bat_first_wins': 0, 'chase_wins': 0, 'total': 0, 'teams': {}})
        ven_total = ven_data.get('total', 0)

        t1_ven_prior = ven_data['teams'].get(t1, [])
        t2_ven_prior = ven_data['teams'].get(t2, [])

        t1_venue_wr = float(np.mean(t1_ven_prior)) if len(t1_ven_prior) > 0 else t1_wr
        t2_venue_wr = float(np.mean(t2_ven_prior)) if len(t2_ven_prior) > 0 else t2_wr
        venue_wr_diff = t1_venue_wr - t2_venue_wr

        bat_first_wins = ven_data.get('bat_first_wins', 0)
        chase_wins = ven_data.get('chase_wins', 0)
        venue_chase_rate = (chase_wins / ven_total) if ven_total > 0 else 0.50
        bat_first_pct = round((bat_first_wins / ven_total) * 100, 1) if ven_total > 0 else 50.0
        chase_pct = round(100.0 - bat_first_pct, 1) if ven_total > 0 else 50.0

        # 5. Toss Dynamics
        toss_winner_is_team1 = 1.0 if toss_winner == t1 else 0.0
        toss_decision_bat = 1.0 if toss_decision == 'bat' else 0.0

        # Vector for inference
        features_dict = {
            'win_rate_diff': win_rate_diff,
            't1_win_rate': t1_wr,
            't2_win_rate': t2_wr,
            'h2h_t1_win_rate': h2h_t1_rate,
            'form_diff': form_diff,
            't1_form_5': t1_form_5,
            't2_form_5': t2_form_5,
            'venue_wr_diff': venue_wr_diff,
            't1_venue_wr': t1_venue_wr,
            't2_venue_wr': t2_venue_wr,
            'venue_chase_rate': venue_chase_rate,
            'toss_winner_is_team1': toss_winner_is_team1,
            'toss_decision_bat': toss_decision_bat
        }
        X_infer = pd.DataFrame([features_dict])[FEATURE_COLUMNS]

        # Select model
        selected_model = self.models.get(model_choice, self.models.get('Logistic Regression', self.best_model))
        prob_t1 = float(selected_model.predict_proba(X_infer)[0, 1])

        # Calibrate / clamp probabilities gracefully
        prob_t1 = max(0.05, min(0.95, prob_t1))
        prob_t2 = 1.0 - prob_t1

        t1_pct = round(prob_t1 * 100, 1)
        t2_pct = round(prob_t2 * 100, 1)

        predicted_winner = t1 if prob_t1 >= 0.50 else t2
        winner_prob = t1_pct if predicted_winner == t1 else t2_pct

        # Factor contributions (Feature impact)
        factors = []
        if win_rate_diff > 0.05:
            factors.append({'name': 'All-Time Win Rate', 'impact': f"{t1} holds higher historical win rate ({t1_wr*100:.1f}% vs {t2_wr*100:.1f}%)", 'favors': t1, 'score': 0.25})
        elif win_rate_diff < -0.05:
            factors.append({'name': 'All-Time Win Rate', 'impact': f"{t2} holds higher historical win rate ({t2_wr*100:.1f}% vs {t1_wr*100:.1f}%)", 'favors': t2, 'score': 0.25})

        if h2h_total >= 3:
            if h2h_t1_rate >= 0.55:
                factors.append({'name': 'Head-to-Head Dominance', 'impact': f"{t1} has won {t1_h2h_wins} of {h2h_total} H2H matches ({h2h_t1_rate*100:.0f}%)", 'favors': t1, 'score': 0.30})
            elif h2h_t1_rate <= 0.45:
                factors.append({'name': 'Head-to-Head Dominance', 'impact': f"{t2} has won {t2_h2h_wins} of {h2h_total} H2H matches ({(1-h2h_t1_rate)*100:.0f}%)", 'favors': t2, 'score': 0.30})

        if form_diff > 0.1:
            factors.append({'name': 'Recent 5-Match Momentum', 'impact': f"{t1} in stronger form ({t1_form_5*100:.0f}% vs {t2_form_5*100:.0f}%)", 'favors': t1, 'score': 0.20})
        elif form_diff < -0.1:
            factors.append({'name': 'Recent 5-Match Momentum', 'impact': f"{t2} in stronger form ({t2_form_5*100:.0f}% vs {t1_form_5*100:.0f}%)", 'favors': t2, 'score': 0.20})

        toss_fav = toss_winner
        toss_text = f"{toss_winner} won toss & elected to {toss_decision.upper()}"
        factors.append({'name': 'Toss & Decision Advantage', 'impact': f"{toss_text} (chasing win rate here: {chase_pct}%)", 'favors': toss_fav, 'score': 0.10})

        return {
            'team1': t1,
            'team2': t2,
            'team1_profile': get_team_profile(t1),
            'team2_profile': get_team_profile(t2),
            'venue': venue,
            'season': season,
            'toss_winner': toss_winner,
            'toss_decision': toss_decision,
            'model_used': model_choice,
            'predicted_winner': predicted_winner,
            'predicted_winner_profile': get_team_profile(predicted_winner),
            'winner_probability': winner_prob,
            'team1_win_prob': t1_pct,
            'team2_win_prob': t2_pct,
            'head_to_head': {
                'total_matches': h2h_total,
                'team1_wins': t1_h2h_wins,
                'team2_wins': t2_h2h_wins,
                'recent_encounters': recent_encounters
            },
            'venue_stats': {
                'venue_name': venue,
                'total_matches': ven_total,
                'bat_first_pct': bat_first_pct,
                'chase_pct': chase_pct,
                'team1_venue_wr': round(t1_venue_wr * 100, 1),
                'team2_venue_wr': round(t2_venue_wr * 100, 1),
                'team1_matches_here': len(t1_ven_prior),
                'team2_matches_here': len(t2_ven_prior)
            },
            'factors': factors,
            'feature_vector': features_dict
        }

    def get_all_venues(self):
        """Returns sorted list of all unique venues in the dataset."""
        return sorted(self.clean_matches['venue'].unique().tolist())

    def get_all_teams(self):
        """Returns list of unique standardized teams in the dataset."""
        teams = set(self.clean_matches['team1']).union(set(self.clean_matches['team2']))
        return sorted(list(teams))

    def get_evaluation_table(self):
        """Returns model evaluation comparison DataFrame."""
        return self.eval_df

    def get_feature_importances(self, model_name='Logistic Regression'):
        """Returns feature importances dictionary for given model."""
        return self.feature_importances.get(model_name, {})
