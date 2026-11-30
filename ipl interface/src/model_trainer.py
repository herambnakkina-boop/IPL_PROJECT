"""
model_trainer.py -- ML Model Training, Baselines, and Evaluation
================================================================
Implements Functional Requirements FR-2.2 to FR-2.6:
  - Level 0 Baseline (Majority Class)
  - Level 1 Baseline (Team 1 Historical Majority)
  - Logistic Regression, Decision Tree, Random Forest
  - Precision@1 Evaluation Metric & Percentage Improvement over Level 1
  - Feature Importance & Model Serialization
"""

import os
import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, confusion_matrix, brier_score_loss

from src.preprocessor import clean_and_preprocess_data
from src.feature_engineering import build_chronological_features, FEATURE_COLUMNS

MODEL_DIR = "models"

def precision_at_1(y_true, y_prob):
    """
    Computes Precision@1 (K=1) for match outcome prediction.
    For each match, the system selects the single highest-probability predicted winner.
    If P(Team 1) >= 0.5, predicted winner is Team 1 (class 1).
    If P(Team 1) < 0.5, predicted winner is Team 2 (class 0).
    Precision@1 measures whether this single selected prediction is correct.
    """
    y_pred = (np.array(y_prob) >= 0.5).astype(int)
    return np.mean(y_pred == np.array(y_true))

def evaluate_level_0_baseline(y_train, y_test):
    """
    Level 0 Baseline: Ignores match inputs and always predicts overall majority class.
    """
    majority_class = int(np.round(np.mean(y_train)))
    y_prob = np.full(len(y_test), 1.0 if majority_class == 1 else 0.0)
    prec1 = precision_at_1(y_test, y_prob)
    acc = accuracy_score(y_test, (y_prob >= 0.5).astype(int))
    return {
        'model_name': 'Level 0 Baseline (Majority Class)',
        'accuracy': acc,
        'precision_at_1': prec1,
        'majority_class': majority_class
    }

def evaluate_level_1_baseline(df_train, df_test):
    """
    Level 1 Baseline: Uses Team 1's historical majority outcome prior to each test match.
    """
    y_test = df_test['target'].values
    y_prob = []
    
    # Historical win rate of Team 1
    for _, row in df_test.iterrows():
        t1_wr = row['t1_win_rate']
        # If Team 1 historically wins >= 50%, predict Team 1 (prob > 0.5)
        y_prob.append(t1_wr)
    
    y_prob = np.array(y_prob)
    prec1 = precision_at_1(y_test, y_prob)
    acc = accuracy_score(y_test, (y_prob >= 0.5).astype(int))
    return {
        'model_name': 'Level 1 Baseline (Team 1 History)',
        'accuracy': acc,
        'precision_at_1': prec1
    }

def train_and_evaluate_all():
    """
    End-to-end pipeline:
      1. Loads & cleans raw match CSV
      2. Computes chronological pre-match features
      3. Splits temporally into Train (80%) and Test (20%)
      4. Evaluates Level 0 & Level 1 Baselines
      5. Trains Logistic Regression, Decision Tree, Random Forest
      6. Calculates Precision@1 and % Improvement over Level 1
      7. Saves models and artifacts for Streamlit UI and Web UI
    """
    os.makedirs(MODEL_DIR, exist_ok=True)

    print("Step 1: Loading & Cleaning Raw Dataset...")
    clean_df = clean_and_preprocess_data()

    print("Step 2: Generating Chronological Anti-Leakage Features...")
    feature_df, historical_state = build_chronological_features(clean_df)

    # Chronological Sports Split (80% Train, 20% Test)
    split_idx = int(len(feature_df) * 0.80)
    train_df = feature_df.iloc[:split_idx].copy()
    test_df = feature_df.iloc[split_idx:].copy()

    X_train = train_df[FEATURE_COLUMNS]
    y_train = train_df['target'].values
    X_test = test_df[FEATURE_COLUMNS]
    y_test = test_df['target'].values

    print(f"Train matches: {len(X_train)} | Test matches: {len(X_test)}")

    # 1. Evaluate Baselines
    l0_metrics = evaluate_level_0_baseline(y_train, y_test)
    l1_metrics = evaluate_level_1_baseline(train_df, test_df)
    l1_prec1 = l1_metrics['precision_at_1']

    # 2. Train ML Models
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, C=1.0, random_state=42),
        'Decision Tree': DecisionTreeClassifier(max_depth=5, min_samples_split=10, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=150, max_depth=6, min_samples_split=8, random_state=42)
    }

    trained_models = {}
    model_eval_results = [
        {
            'Model': l0_metrics['model_name'],
            'Precision@1': round(l0_metrics['precision_at_1'] * 100, 2),
            'Accuracy (%)': round(l0_metrics['accuracy'] * 100, 2),
            'Improvement over L1 (%)': round(((l0_metrics['precision_at_1'] - l1_prec1) / l1_prec1) * 100, 2),
            'Type': 'Baseline'
        },
        {
            'Model': l1_metrics['model_name'],
            'Precision@1': round(l1_metrics['precision_at_1'] * 100, 2),
            'Accuracy (%)': round(l1_metrics['accuracy'] * 100, 2),
            'Improvement over L1 (%)': 0.0,
            'Type': 'Baseline (Benchmark)'
        }
    ]

    feature_importances = {}

    for name, model in models.items():
        model.fit(X_train, y_train)
        trained_models[name] = model

        # Predict probabilities on test set
        test_probs = model.predict_proba(X_test)[:, 1]
        test_preds = (test_probs >= 0.5).astype(int)

        prec1 = precision_at_1(y_test, test_probs)
        acc = accuracy_score(y_test, test_preds)
        imp = ((prec1 - l1_prec1) / l1_prec1) * 100

        model_eval_results.append({
            'Model': name,
            'Precision@1': round(prec1 * 100, 2),
            'Accuracy (%)': round(acc * 100, 2),
            'Improvement over L1 (%)': round(imp, 2),
            'Type': 'Supervised ML'
        })

        # Feature Importance
        if hasattr(model, 'feature_importances_'):
            fi = dict(zip(FEATURE_COLUMNS, [float(x) for x in model.feature_importances_]))
            feature_importances[name] = fi
        elif hasattr(model, 'coef_'):
            fi = dict(zip(FEATURE_COLUMNS, [float(abs(x)) for x in model.coef_[0]]))
            feature_importances[name] = fi

    eval_df = pd.DataFrame(model_eval_results)
    print("\n--- MODEL COMPARISON BENCHMARK (SRS Section 4 & 5.2) ---")
    print(eval_df.to_string(index=False))

    # Save Best Model (Random Forest is prime for sports tabular features)
    best_model_name = 'Random Forest'
    best_model = trained_models[best_model_name]

    # Save artifacts
    joblib.dump(best_model, os.path.join(MODEL_DIR, "best_model.joblib"))
    joblib.dump(trained_models, os.path.join(MODEL_DIR, "all_models.joblib"))
    joblib.dump(historical_state, os.path.join(MODEL_DIR, "historical_state.joblib"))
    joblib.dump(eval_df, os.path.join(MODEL_DIR, "evaluation_metrics.joblib"))
    joblib.dump(feature_importances, os.path.join(MODEL_DIR, "feature_importances.joblib"))
    joblib.dump(clean_df, os.path.join(MODEL_DIR, "clean_matches.joblib"))

    print("\nArtifacts saved successfully in 'models/' directory.")
    return eval_df, feature_importances, historical_state

if __name__ == "__main__":
    train_and_evaluate_all()
