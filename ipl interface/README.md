# IPL Match Outcome Predictor: Win Probability Engine for Team Strategy

**Bachelor of Technology in Computer Science & Engineering - AI**  
**GLA University, Greater Noida**  
**Submitted by:** N. Heramb Surya Harshit (Roll No. 22515500063 | Section: AIML-ND)  
**Under the Supervision of:** Palash Raghuwanshi  
**Specification Reference:** Software Requirement Specification (SRS v1.0)  

---

## 🌟 Overview & UI/UX Design System

This system is an **IPL Pre-Match Outcome Predictor & Strategy Engine** developed strictly in accordance with **SRS Version 1.0**. It predicts the likely winner and class probabilities between any two IPL franchises using 1,169 matches from the 2008–2025 IPL dataset.

### 🎨 Franchise Jersey & Color Theming System
The UI/UX dynamically transforms its stadium duel atmosphere and styling based on the two selected teams:

| Franchise | Short | Primary Jersey Color | Secondary Color | Crest / Motto |
|---|---|---|---|---|
| **Chennai Super Kings** | CSK | `#FDB913` (Canary Yellow) | `#005DA0` (Lion Blue) | 🦁 *"Whistle Podu"* |
| **Mumbai Indians** | MI | `#004BA0` (Cobalt Blue) | `#D1AB3E` (Championship Gold) | 🌀 *"Duniya Hila Denge"* |
| **Royal Challengers Bengaluru** | RCB | `#EC1C24` (Crimson Fire Red) | `#1B295B` (Dark Royal Navy) | 👑 *"Ee Sala Cup Namde"* |
| **Kolkata Knight Riders** | KKR | `#3A225D` (Knight Imperial Purple) | `#E5B638` (Armour Gold) | ⚔️ *"Korbo Lorbo Jeetbo"* |
| **Rajasthan Royals** | RR | `#EA1A85` (Jaipur Royal Pink) | `#004BA0` (Regal Blue) | 🛡️ *"Halla Bol"* |
| **Sunrisers Hyderabad** | SRH | `#F26522` (Fiery Orange) | `#121212` (Onyx Black) | 🦅 *"Orange Army"* |
| **Delhi Capitals** | DC | `#004C97` (Capital Blue) | `#EF3829` (Roaring Red) | 🐯 *"Roar Macha"* |
| **Punjab Kings** | PBKS | `#DD1F2D` (Sadda Red) | `#D2A758` (Prestige Gold) | 🦁 *"Sadda Punjab"* |
| **Gujarat Titans** | GT | `#1B2133` (Titan Navy) | `#C29F42` (Champagne Gold) | ⚡ *"Aava De"* |
| **Lucknow Super Giants** | LSG | `#00A3E0` (Adab Sky Cyan) | `#F58220` (Sunset Orange) | 🦅 *"Ab Apni Baari Hai"* |

---

## 🏗️ System Architecture (Figure 2.1 in SRS)

```
IPL Match CSV (2008-2025)
       │
       ▼
Data Preprocessor (Standardization, Missing Values, FR-1.1 - FR-1.5)
       │
       ▼
Chronological Feature Engineering (Anti-Leakage Historical Metrics, FR-2.1)
       │
       ▼
Baseline Module (Level 0 & Level 1, FR-2.2)
       │
       ▼
Model Trainer (Logistic Regression, Decision Tree, Random Forest, FR-2.3)
       │
       ▼
Evaluation Module (Precision@1 & % Improvement, FR-2.4 - FR-2.6)
       │
       ▼
Prediction & Explainability Engine (FR-4.1 - FR-4.4)
       │
       ├─────────────────────────────────────────┐
       ▼                                         ▼
Streamlit User Interface (app.py)     Standalone Web Application (index.html)
```

---

## 🏆 Model Benchmark & Evaluation (SRS Section 4 & 5.2)

Evaluated on unseen chronological test matches (Seasons 15–18):

| Model Architecture | Category | Precision@1 (K=1) | Accuracy (%) | Improvement over Level 1 |
|---|---|---|---|---|
| **Level 0 Baseline** | Majority Class | 50.00% | 50.00% | -1.71% |
| **Level 1 Baseline** | Team 1 History | 50.87% | 50.87% | 0.00% (Benchmark) |
| **Logistic Regression** | Supervised ML | **51.30%** | **51.30%** | **+0.85%** ⭐ (Release Model) |
| **Decision Tree** | Supervised ML | 47.39% | 47.39% | -6.84% |
| **Random Forest** | Supervised ML | 47.39% | 47.39% | -6.84% |

---

## 🚀 Running the Applications

### 1. Streamlit Application
```powershell
python -m streamlit run app.py
```
Open your browser at: **`http://localhost:8501`**

### 2. Standalone Web Application
```powershell
python -m http.server 8080
```
Open your browser at: **`http://localhost:8080`** or open `index.html` directly.
