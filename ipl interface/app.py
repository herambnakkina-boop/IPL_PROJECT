"""
app.py -- IPL Match Outcome Predictor: Win Probability Engine for Team Strategy
================================================================================
Academic Project Software Requirement Specification (SRS v1.0)
GLA University, Greater Noida
Submitted by: N. Heramb Surya Harshit (Roll No. 22515500063)
"""

import os
import sys
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
    
# Add workspace to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.team_profiles import (
    TEAM_PROFILES,
    TEAM_NAME_STANDARDIZATION,
    ACTIVE_TEAMS,
    get_team_profile,
    generate_jersey_svg
)
from src.prediction_engine import IPLPredictionEngine

import textwrap

def render_html(html_str: str):
    dedented = textwrap.dedent(html_str).strip()
    if hasattr(st, "html"):
        st.html(dedented)
    else:
        st.markdown(dedented, unsafe_allow_html=True)


# ==============================================================================
# STREAMLIT PAGE CONFIGURATION
# ==============================================================================
st.set_page_config(
    page_title="IPL Match Outcome Predictor | Win Probability Engine",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Engine
@st.cache_resource
def load_engine():
    return IPLPredictionEngine()

engine = load_engine()
all_teams = engine.get_all_teams()
all_venues = engine.get_all_venues()

# Default Teams
default_t1 = "Chennai Super Kings"
default_t2 = "Mumbai Indians"

# ==============================================================================
# SIDEBAR CONTROLS (SRS Functional Requirements FR-4.1)
# ==============================================================================
st.sidebar.markdown("""
<div style="text-align: center; padding: 12px 0; margin-bottom: 12px; border-bottom: 1px solid rgba(255,255,255,0.1);">
    <h2 style="margin: 0; font-size: 1.35rem; color: #FFF; font-weight: 800; letter-spacing: 0.5px;">IPL STRATEGY ENGINE</h2>
    <span style="font-size: 0.75rem; color: #94A3B8; text-transform: uppercase; letter-spacing: 1px;">Pre-Match Outcome Predictor</span>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("### 🏟️ Match Configuration")

team1_choice = st.sidebar.selectbox(
    "Team 1 (First Contender)",
    options=all_teams,
    index=all_teams.index(default_t1) if default_t1 in all_teams else 0,
    key="select_team1"
)

# Ensure Team 2 is distinct
filtered_t2 = [t for t in all_teams if t != team1_choice]
team2_choice = st.sidebar.selectbox(
    "Team 2 (Opponent)",
    options=filtered_t2,
    index=filtered_t2.index(default_t2) if default_t2 in filtered_t2 else 0,
    key="select_team2"
)

# Retrieve franchise profiles for dynamic jersey styling
t1_prof = get_team_profile(team1_choice)
t2_prof = get_team_profile(team2_choice)

# Venue selection
default_venue = t1_prof.get("home_ground", all_venues[0])
venue_idx = all_venues.index(default_venue) if default_venue in all_venues else 0
venue_choice = st.sidebar.selectbox("Match Venue / Stadium", options=all_venues, index=venue_idx)

# Season selection
season_choice = st.sidebar.slider("IPL Season", min_value=1, max_value=18, value=18, help="Season 18 corresponds to the 2025 IPL Season.")

st.sidebar.markdown("---")
st.sidebar.markdown("### 🪙 Toss Dynamics")

toss_winner_choice = st.sidebar.radio(
    "Toss Winner",
    options=[team1_choice, team2_choice],
    index=0,
    horizontal=True
)

toss_decision_choice = st.sidebar.radio(
    "Toss Decision",
    options=["Field", "Bat"],
    index=0,
    horizontal=True
)

st.sidebar.markdown("---")
model_choice = st.sidebar.selectbox(
    "Machine Learning Classifier",
    options=["Logistic Regression", "Random Forest", "Decision Tree"],
    index=0,
    help="Logistic Regression achieved highest Precision@1 on chronological test data (+0.85% over Level 1 Baseline)."
)

# Run Inference
prediction = engine.predict(
    team1=team1_choice,
    team2=team2_choice,
    venue=venue_choice,
    season=season_choice,
    toss_winner=toss_winner_choice,
    toss_decision=toss_decision_choice.lower(),
    model_choice=model_choice
)

winner_prof = prediction['predicted_winner_profile']

# ==============================================================================
# DYNAMIC INJECTED CSS WITH JERSEY COLOR SCHEMES
# ==============================================================================
render_html(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    :root {{
        --t1-primary: {t1_prof['primary_color']};
        --t1-secondary: {t1_prof['secondary_color']};
        --t1-glow: {t1_prof['duel_glow']};
        --t2-primary: {t2_prof['primary_color']};
        --t2-secondary: {t2_prof['secondary_color']};
        --t2-glow: {t2_prof['duel_glow']};
        --winner-color: {winner_prof['primary_color']};
    }}

    .stApp {{
        background: radial-gradient(circle at 10% 20%, rgba(15, 23, 42, 0.98), rgba(10, 15, 29, 1)),
                    radial-gradient(circle at 90% 80%, {t2_prof['duel_glow']}, transparent 40%),
                    radial-gradient(circle at 10% 80%, {t1_prof['duel_glow']}, transparent 40%);
        color: #F8FAFC;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    /* Global Headings */
    h1, h2, h3, h4, h5, h6 {{
        font-family: 'Outfit', sans-serif !important;
        font-weight: 800 !important;
        letter-spacing: -0.02em;
    }}

    /* Hero Banner */
    .hero-container {{
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0.01) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(12px);
        border-radius: 20px;
        padding: 24px 30px;
        margin-bottom: 24px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
    }}

    .hero-container::before {{
        content: '';
        position: absolute;
        top: 0; left: 0; width: 50%; height: 4px;
        background: linear-gradient(90deg, {t1_prof['primary_color']}, transparent);
    }}
    .hero-container::after {{
        content: '';
        position: absolute;
        top: 0; right: 0; width: 50%; height: 4px;
        background: linear-gradient(-90deg, {t2_prof['primary_color']}, transparent);
    }}

    /* Duel Arena Arena Card */
    .arena-card {{
        background: rgba(15, 23, 42, 0.7);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 20px;
        position: relative;
        transition: all 0.3s ease;
        overflow: hidden;
    }}
    .arena-card:hover {{
        border-color: rgba(255, 255, 255, 0.2);
        box-shadow: 0 12px 30px rgba(0,0,0,0.4);
    }}

    .team-badge-pill {{
        display: inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 8px;
    }}

    /* Dual Probability Bar */
    .prob-bar-wrapper {{
        background: rgba(255, 255, 255, 0.06);
        border-radius: 14px;
        height: 28px;
        width: 100%;
        overflow: hidden;
        display: flex;
        box-shadow: inset 0 2px 8px rgba(0,0,0,0.4);
        margin: 16px 0;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }}
    .prob-segment-t1 {{
        background: linear-gradient(90deg, {t1_prof['primary_color']}, {t1_prof['secondary_color']});
        height: 100%;
        display: flex;
        align-items: center;
        justify-content: flex-start;
        padding-left: 12px;
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 0.85rem;
        color: #FFF;
        text-shadow: 0 1px 3px rgba(0,0,0,0.8);
        transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    .prob-segment-t2 {{
        background: linear-gradient(90deg, {t2_prof['secondary_color']}, {t2_prof['primary_color']});
        height: 100%;
        display: flex;
        align-items: center;
        justify-content: flex-end;
        padding-right: 12px;
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 0.85rem;
        color: #FFF;
        text-shadow: 0 1px 3px rgba(0,0,0,0.8);
        transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }}

    /* Winner Spotlight Banner */
    .winner-spotlight {{
        background: linear-gradient(135deg, rgba(15, 23, 42, 0.95), rgba(30, 41, 59, 0.95));
        border: 2px solid {winner_prof['primary_color']};
        box-shadow: 0 0 35px {winner_prof['duel_glow']};
        border-radius: 18px;
        padding: 20px 24px;
        text-align: center;
        margin: 18px 0;
    }}

    /* Custom Metric Tiles */
    .metric-chip {{
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 12px;
        padding: 12px 14px;
        text-align: center;
    }}
    .metric-chip-value {{
        font-family: 'Outfit', sans-serif;
        font-size: 1.45rem;
        font-weight: 800;
        margin: 2px 0;
    }}
    .metric-chip-label {{
        font-size: 0.72rem;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}

    /* Factor List Card */
    .factor-item {{
        background: rgba(255, 255, 255, 0.02);
        border-left: 3px solid #38BDF8;
        border-radius: 0 8px 8px 0;
        padding: 10px 14px;
        margin-bottom: 8px;
        font-size: 0.88rem;
    }}
</style>
""")

# ==============================================================================
# HEADER HERO BANNER
# ==============================================================================
render_html(f"""
<div class="hero-container">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 14px;">
        <div>
            <div style="display: flex; align-items: center; gap: 10px;">
                <span style="font-size: 1.8rem;">🏏</span>
                <h1 style="margin: 0; font-size: 1.9rem; color: #FFFFFF;">
                    IPL MATCH OUTCOME PREDICTOR
                </h1>
            </div>
            <p style="margin: 6px 0 0 0; color: #94A3B8; font-size: 0.95rem;">
                Win Probability Engine for Team Strategy & Analyst Decision Support (SRS v1.0 Compliance)
            </p>
        </div>
        <div style="text-align: right; display: flex; flex-direction: column; gap: 4px;">
            <span style="background: rgba(255, 255, 255, 0.08); padding: 4px 10px; border-radius: 6px; font-size: 0.75rem; color: #E2E8F0; font-weight: 600;">
                GLA University | B.Tech CSE (AIML-ND)
            </span>
            <span style="color: #64748B; font-size: 0.72rem;">
                Analyst: N. Heramb Surya Harshit • Supervisor: Palash Raghuwanshi
            </span>
        </div>
    </div>
</div>
""")

# Main Navigation Tabs (SRS Architecture: Prediction, Analytics, Explainability, Model Benchmark)
tab_duel, tab_analytics, tab_explain, tab_evaluation = st.tabs([
    "⚔️ Match Duel & Prediction Arena",
    "📊 Franchise & Venue Analytics",
    "🧠 Strategy Factors & Explainability",
    "🏆 Model Benchmark & SRS Evaluation"
])

# ==============================================================================
# TAB 1: MATCH DUEL & PREDICTION ARENA
# ==============================================================================
with tab_duel:
    col_t1, col_vs, col_t2 = st.columns([1.2, 1.6, 1.2])

    with col_t1:
        render_html(f"""
        <div class="arena-card" style="border-top: 4px solid {t1_prof['primary_color']}; text-align: center;">
            <div class="team-badge-pill" style="background: {t1_prof['primary_color']}; color: {t1_prof['text_color']};">
                {t1_prof['short_name']} • TEAM 1
            </div>
            <h3 style="margin: 4px 0; color: #FFF; font-size: 1.4rem;">{team1_choice}</h3>
            <div style="color: #94A3B8; font-size: 0.82rem; margin-bottom: 12px;">"{t1_prof['motto']}"</div>
            
            <div style="width: 170px; height: 195px; margin: 0 auto;">
                {generate_jersey_svg(team1_choice, number=t1_prof.get('default_number', '07'), player_name=t1_prof.get('captain', t1_prof.get('default_player', 'Team 1')))}
            </div>
            
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 14px;">
                <div class="metric-chip">
                    <div class="metric-chip-label">Captain</div>
                    <div style="font-weight: 700; font-size: 0.88rem; color: #E2E8F0;">{t1_prof.get('captain', t1_prof.get('default_player', 'Captain'))}</div>
                </div>
                <div class="metric-chip">
                    <div class="metric-chip-label">IPL Titles</div>
                    <div class="metric-chip-value" style="color: {t1_prof['primary_color']};">{t1_prof['titles']} 🏆</div>
                </div>
            </div>
        </div>
        """)

    with col_vs:
        render_html(f"""
        <div class="arena-card" style="text-align: center; display: flex; flex-direction: column; justify-content: center; height: 100%;">
            <div style="display: inline-block; margin-bottom: 4px;">
                <span style="font-size: 0.8rem; background: rgba(255,255,255,0.06); padding: 4px 12px; border-radius: 999px; color: #94A3B8;">
                    📍 {venue_choice.split(',')[0]} (Season {season_choice})
                </span>
            </div>

            <div style="margin: 10px 0;">
                <span style="font-family: 'Outfit'; font-size: 2.8rem; font-weight: 900; background: linear-gradient(135deg, {t1_prof['primary_color']}, #FFF, {t2_prof['primary_color']}); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                    CLASH OF FRANCHISES
                </span>
            </div>

            <!-- Dual Probability Split Bar -->
            <div class="prob-bar-wrapper">
                <div class="prob-segment-t1" style="width: {prediction['team1_win_prob']}%;">
                    {t1_prof['short_name']} {prediction['team1_win_prob']}%
                </div>
                <div class="prob-segment-t2" style="width: {prediction['team2_win_prob']}%;">
                    {prediction['team2_win_prob']}% {t2_prof['short_name']}
                </div>
            </div>

            <!-- Winner Spotlight -->
            <div class="winner-spotlight">
                <div style="font-size: 0.78rem; text-transform: uppercase; color: #94A3B8; letter-spacing: 1px;">
                    🎯 PREDICTED WINNER • {model_choice.upper()}
                </div>
                <div style="font-size: 1.85rem; font-weight: 900; color: {winner_prof['primary_color']}; margin: 4px 0;">
                    {prediction['predicted_winner']}
                </div>
                <div style="display: flex; justify-content: center; align-items: center; gap: 8px; font-size: 0.9rem; color: #CBD5E1;">
                    <span>Win Confidence:</span>
                    <strong style="color: #FFF; font-size: 1.1rem;">{prediction['winner_probability']}%</strong>
                    <span style="background: rgba(34, 197, 94, 0.15); color: #4ADE80; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; font-weight: 700;">
                        HIGH PROBABILITY
                    </span>
                </div>
            </div>

            <div style="font-size: 0.78rem; color: #94A3B8;">
                🪙 Toss won by <strong style="color: #FFF;">{toss_winner_choice}</strong> (Elected to {toss_decision_choice.upper()})
            </div>
        </div>
        """)

    with col_t2:
        render_html(f"""
        <div class="arena-card" style="border-top: 4px solid {t2_prof['primary_color']}; text-align: center;">
            <div class="team-badge-pill" style="background: {t2_prof['primary_color']}; color: {t2_prof['text_color']};">
                {t2_prof['short_name']} • TEAM 2
            </div>
            <h3 style="margin: 4px 0; color: #FFF; font-size: 1.4rem;">{team2_choice}</h3>
            <div style="color: #94A3B8; font-size: 0.82rem; margin-bottom: 12px;">"{t2_prof['motto']}"</div>
            
            <div style="width: 170px; height: 195px; margin: 0 auto;">
                {generate_jersey_svg(team2_choice, number=t2_prof.get('default_number', '45'), player_name=t2_prof.get('captain', t2_prof.get('default_player', 'Team 2')))}
            </div>
            
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-top: 14px;">
                <div class="metric-chip">
                    <div class="metric-chip-label">Captain</div>
                    <div style="font-weight: 700; font-size: 0.88rem; color: #E2E8F0;">{t2_prof.get('captain', t2_prof.get('default_player', 'Captain'))}</div>
                </div>
                <div class="metric-chip">
                    <div class="metric-chip-label">IPL Titles</div>
                    <div class="metric-chip-value" style="color: {t2_prof['primary_color']};">{t2_prof['titles']} 🏆</div>
                </div>
            </div>
        </div>
        """)

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Secondary Grid: Head-to-Head & Venue Pitch Report
    subcol1, subcol2, subcol3 = st.columns([1, 1, 1])

    with subcol1:
        h2h = prediction['head_to_head']
        render_html(f"""
        <div class="arena-card">
            <h4 style="margin: 0 0 12px 0; color: #FFF; font-size: 1.1rem; display: flex; align-items: center; gap: 8px;">
                <span>⚔️</span> Head-to-Head History
            </h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; text-align: center; margin-bottom: 12px;">
                <div class="metric-chip">
                    <div class="metric-chip-label">Total</div>
                    <div class="metric-chip-value" style="color: #FFF;">{h2h['total_matches']}</div>
                </div>
                <div class="metric-chip">
                    <div class="metric-chip-label">{t1_prof['short_name']} Wins</div>
                    <div class="metric-chip-value" style="color: {t1_prof['primary_color']};">{h2h['team1_wins']}</div>
                </div>
                <div class="metric-chip">
                    <div class="metric-chip-label">{t2_prof['short_name']} Wins</div>
                    <div class="metric-chip-value" style="color: {t2_prof['primary_color']};">{h2h['team2_wins']}</div>
                </div>
            </div>
            <div style="font-size: 0.82rem; color: #94A3B8;">
                {team1_choice} vs {team2_choice} rivalry spans {h2h['total_matches']} matches in IPL history.
            </div>
        </div>
        """)

    with subcol2:
        vstats = prediction['venue_stats']
        render_html(f"""
        <div class="arena-card">
            <h4 style="margin: 0 0 12px 0; color: #FFF; font-size: 1.1rem; display: flex; align-items: center; gap: 8px;">
                <span>🏟️</span> Stadium Pitch Profile
            </h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; text-align: center; margin-bottom: 12px;">
                <div class="metric-chip">
                    <div class="metric-chip-label">Defending (Bat 1st)</div>
                    <div class="metric-chip-value" style="color: #38BDF8;">{vstats['bat_first_pct']}%</div>
                </div>
                <div class="metric-chip">
                    <div class="metric-chip-label">Chasing Win %</div>
                    <div class="metric-chip-value" style="color: #34D399;">{vstats['chase_pct']}%</div>
                </div>
            </div>
            <div style="font-size: 0.82rem; color: #94A3B8;">
                Venue sample: <strong style="color: #FFF;">{vstats['total_matches']} matches</strong> recorded at {venue_choice.split(',')[0]}.
            </div>
        </div>
        """)

    with subcol3:
        render_html(f"""
        <div class="arena-card">
            <h4 style="margin: 0 0 12px 0; color: #FFF; font-size: 1.1rem; display: flex; align-items: center; gap: 8px;">
                <span>⚡</span> Strategic Toss Advantage
            </h4>
            <div style="margin-bottom: 10px;">
                <div class="metric-chip" style="text-align: left; margin-bottom: 8px;">
                    <div style="font-size: 0.82rem; color: #E2E8F0;">
                        Toss winner <strong>{toss_winner_choice}</strong> chose to <strong>{toss_decision_choice.upper()}</strong>.
                    </div>
                </div>
                <div class="metric-chip" style="text-align: left;">
                    <div style="font-size: 0.82rem; color: #94A3B8;">
                        Chasing success rate at this stadium is <strong>{vstats['chase_pct']}%</strong>.
                    </div>
                </div>
            </div>
        </div>
        """)

# ==============================================================================
# TAB 2: FRANCHISE & VENUE ANALYTICS
# ==============================================================================
with tab_analytics:
    st.markdown("### 📊 Historical IPL Franchise & Stadium Analytics (2008–2025)")
    st.markdown("Explore chronological trends, team win rates, head-to-head records, and venue characteristics.")

    c1, c2 = st.columns(2)
    with c1:
        # Franchise Head to Head Donut
        h2h_fig = go.Figure(data=[go.Pie(
            labels=[team1_choice, team2_choice],
            values=[prediction['head_to_head']['team1_wins'], prediction['head_to_head']['team2_wins']],
            hole=0.6,
            marker_colors=[t1_prof['primary_color'], t2_prof['primary_color']],
            textinfo='label+value+percent'
        )])
        h2h_fig.update_layout(
            title=f"All-Time Head-to-Head: {t1_prof['short_name']} vs {t2_prof['short_name']}",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#FFF', family='Outfit'),
            margin=dict(t=40, b=20, l=20, r=20),
            showlegend=False
        )
        st.plotly_chart(h2h_fig, use_container_width=True)

    with c2:
        # Venue Pitch Advantage Bar
        venue_fig = go.Figure(data=[
            go.Bar(name='Bat First (Defend)', x=['Venue Tendency'], y=[prediction['venue_stats']['bat_first_pct']], marker_color='#38BDF8'),
            go.Bar(name='Chase', x=['Venue Tendency'], y=[prediction['venue_stats']['chase_pct']], marker_color='#34D399')
        ])
        venue_fig.update_layout(
            title=f"Pitch Behavior: {venue_choice.split(',')[0]}",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#FFF', family='Outfit'),
            barmode='stack',
            yaxis=dict(title="Win Percentage (%)", range=[0, 100]),
            margin=dict(t=40, b=20, l=20, r=20)
        )
        st.plotly_chart(venue_fig, use_container_width=True)

    # Recent Encounters Table
    if prediction['head_to_head']['recent_encounters']:
        st.markdown(f"#### 📅 Recent Matches: {team1_choice} vs {team2_choice}")
        enc_df = pd.DataFrame(prediction['head_to_head']['recent_encounters'])
        st.dataframe(
            enc_df.rename(columns={
                'date': 'Match Date',
                'winner': 'Match Winner',
                'margin': 'Victory Margin',
                'venue': 'Stadium',
                'potm': 'Player of Match'
            }),
            use_container_width=True,
            hide_index=True
        )

# ==============================================================================
# TAB 3: STRATEGY FACTORS & EXPLAINABILITY (SRS FR-4.4)
# ==============================================================================
with tab_explain:
    st.markdown("### 🧠 Prediction Explainability & Decision Drivers")
    render_html("""
    In compliance with **SRS Section 4 & FR-4.4**, the system provides transparent rationale behind
    model win probabilities by identifying influential pre-match signals.
    """)

    col_fact, col_fi = st.columns([1.2, 1.4])

    with col_fact:
        st.markdown(f"#### 🔍 Key Deciding Factors for This Match")
        for factor in prediction['factors']:
            fav_color = t1_prof['primary_color'] if factor['favors'] == team1_choice else t2_prof['primary_color']
            st.markdown(f"""
            <div class="factor-item" style="border-left-color: {fav_color};">
                <div style="font-weight: 700; color: #FFF; margin-bottom: 2px;">
                    {factor['name']} <span style="font-size: 0.75rem; color: {fav_color};">▸ Favors {factor['favors']}</span>
                </div>
                <div style="color: #94A3B8; font-size: 0.82rem;">{factor['impact']}</div>
            </div>
            """)

    with col_fi:
        st.markdown(f"#### 📈 Global Feature Importance ({model_choice})")
        fi_dict = engine.get_feature_importances(model_choice)
        if fi_dict:
            fi_df = pd.DataFrame(list(fi_dict.items()), columns=['Feature', 'Importance']).sort_values('Importance', ascending=True)
            fi_fig = px.bar(
                fi_df,
                x='Importance',
                y='Feature',
                orientation='h',
                color_discrete_sequence=['#38BDF8']
            )
            fi_fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#FFF', family='Outfit'),
                margin=dict(t=20, b=20, l=20, r=20),
                xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)'),
                yaxis=dict(showgrid=False)
            )
            st.plotly_chart(fi_fig, use_container_width=True)

# ==============================================================================
# TAB 4: MODEL BENCHMARK & SRS EVALUATION (SRS FR-2.2 - 2.6)
# ==============================================================================
with tab_evaluation:
    st.markdown("### 🏆 Academic Model Benchmark & SRS Acceptance Verification")
    render_html("""
    Evaluation of the supervised machine-learning system against **Level 0** and **Level 1** baselines
    using **Precision@1 (K=1)** as the primary evaluation metric (SRS Section 3 & 4).
    """)

    eval_df = engine.get_evaluation_table()

    st.dataframe(
        eval_df.style.highlight_max(subset=['Precision@1'], color='#1E3A8A'),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("""
    #### 📋 Evaluation Methodology & SRS Compliance Notes:
    - **Chronological Data Partitioning**: Preserves temporal integrity (Train: Seasons 1–14, Test: Seasons 15–18).
    - **Data Leakage Immunity (SRS Section 3.1)**: Excludes all in-match statistics (runs scored, wickets, margins, POTM, post-match winner).
    - **Primary Metric Precision@1**: Measures precision when predicting the top-1 likely winner for team strategy.
    - **Improvement Formula**: `((Model_Precision@1 - Level1_Precision@1) / Level1_Precision@1) * 100`.
    """)

# ==============================================================================
# FOOTER
# ==============================================================================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #64748B; font-size: 0.78rem; padding-bottom: 20px;">
    <strong>IPL Match Outcome Predictor</strong> • Supervised Win Probability Engine • GLA University, Greater Noida<br/>
    Academic Capstone Project SRS v1.0 • Built with Streamlit, Scikit-Learn & Plotly
</div>
""")
