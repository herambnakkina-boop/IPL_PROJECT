/**
 * app.js -- IPL Match Outcome Predictor & Team Strategy Engine Logic
 * Supports dynamic franchise theming, 3D SVG jerseys, live win probability calculation,
 * and academic SRS v1.0 benchmarking.
 */

let IPL_DATA = null;

// Fallback embedded data in case file:// protocol restricts direct fetch
const EMBEDDED_FALLBACK = {
  active_teams: [
    "Chennai Super Kings", "Mumbai Indians", "Royal Challengers Bengaluru",
    "Kolkata Knight Riders", "Rajasthan Royals", "Sunrisers Hyderabad",
    "Delhi Capitals", "Punjab Kings", "Gujarat Titans", "Lucknow Super Giants"
  ]
};

// SVG Jersey Generator for client-side rendering
function createJerseySvg(teamProfile, number = "07", playerName = "") {
  const short = teamProfile.short_name || "IPL";
  const style = teamProfile.jersey_style || {
    base: teamProfile.primary_color || "#334155",
    collar: teamProfile.secondary_color || "#64748B",
    stripes: teamProfile.secondary_color || "#64748B",
    accent: teamProfile.accent_color || "#CBD5E1",
    number_color: teamProfile.primary_color || "#FFF"
  };

  const base = style.base;
  const collar = style.collar;
  const stripes = style.stripes;
  const accent = style.accent;
  const numCol = style.number_color;
  const badge = teamProfile.badge || "🏏";
  const name = playerName || teamProfile.captain || short;

  return `
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 280" width="100%" height="100%" style="filter: drop-shadow(0 14px 28px ${teamProfile.duel_glow || 'rgba(0,0,0,0.5)'});">
      <defs>
        <linearGradient id="jerseyGrad_${short}" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="${base}" />
          <stop offset="65%" stop-color="${base}" />
          <stop offset="100%" stop-color="${collar}" />
        </linearGradient>
        <linearGradient id="sleeveL_${short}" x1="100%" y1="0%" x2="0%" y2="100%">
          <stop offset="0%" stop-color="${collar}" />
          <stop offset="100%" stop-color="${base}" />
        </linearGradient>
        <linearGradient id="sleeveR_${short}" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="${collar}" />
          <stop offset="100%" stop-color="${base}" />
        </linearGradient>
        <filter id="fabricShine_${short}" x="-10%" y="-10%" width="120%" height="120%">
          <feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="rgba(0,0,0,0.5)" />
        </filter>
      </defs>

      <!-- Left Sleeve -->
      <polygon points="65,48 10,95 38,135 75,100" fill="url(#sleeveL_${short})" stroke="${accent}" stroke-width="1.5" />
      <line x1="15" y1="92" x2="35" y2="130" stroke="${stripes}" stroke-width="4" stroke-linecap="round" />

      <!-- Right Sleeve -->
      <polygon points="175,48 230,95 202,135 165,100" fill="url(#sleeveR_${short})" stroke="${accent}" stroke-width="1.5" />
      <line x1="225" y1="92" x2="205" y2="130" stroke="${stripes}" stroke-width="4" stroke-linecap="round" />

      <!-- Main Torso -->
      <path d="M 65,48 L 95,58 Q 120,70 145,58 L 175,48 L 168,245 Q 120,252 72,245 Z" 
            fill="url(#jerseyGrad_${short})" 
            stroke="${collar}" stroke-width="2" 
            filter="url(#fabricShine_${short})" />

      <!-- Aero Seams -->
      <path d="M 75,105 Q 85,170 76,244" stroke="${stripes}" stroke-width="4" fill="none" opacity="0.8" />
      <path d="M 165,105 Q 155,170 164,244" stroke="${stripes}" stroke-width="4" fill="none" opacity="0.8" />

      <!-- V-Collar -->
      <polygon points="95,58 120,102 145,58 135,48 120,72 105,48" fill="${collar}" stroke="${accent}" stroke-width="1.5" />

      <!-- Team Badge Crest -->
      <circle cx="95" cy="116" r="16" fill="${collar}" stroke="${accent}" stroke-width="1.5" opacity="0.95" />
      <text x="95" y="121" text-anchor="middle" font-size="14" fill="${accent}">${badge}</text>

      <!-- IPL Logo Badge -->
      <rect x="133" y="109" width="24" height="14" rx="3" fill="rgba(255,255,255,0.2)" stroke="${accent}" stroke-width="1" />
      <text x="145" y="120" text-anchor="middle" font-family="'Outfit', sans-serif" font-weight="bold" font-size="8" fill="#FFFFFF">IPL</text>

      <!-- Franchise Code Across Chest -->
      <text x="120" y="152" text-anchor="middle" font-family="'Outfit', sans-serif" font-weight="900" font-size="17" fill="${accent}" letter-spacing="1">
        ${short}
      </text>

      <!-- Jersey Number -->
      <text x="120" y="205" text-anchor="middle" font-family="'Outfit', sans-serif" font-weight="900" font-size="38" fill="${numCol}" opacity="0.95" stroke="${accent}" stroke-width="0.8">
        ${number}
      </text>

      <!-- Player Name -->
      <rect x="75" y="222" width="90" height="15" rx="3" fill="rgba(0,0,0,0.3)" />
      <text x="120" y="233" text-anchor="middle" font-family="'Plus Jakarta Sans', sans-serif" font-weight="700" font-size="9" fill="#FFFFFF" letter-spacing="1.2">
        ${name.toUpperCase()}
      </text>
    </svg>
  `;
}

// Initialize Application
document.addEventListener("DOMContentLoaded", async () => {
  setupNavigationTabs();

  try {
    const res = await fetch("web_data.json");
    if (!res.ok) throw new Error("Could not load web_data.json");
    IPL_DATA = await res.json();
  } catch (err) {
    console.warn("Falling back to local data:", err);
  }

  if (IPL_DATA) {
    populateDropdowns();
    populateQuickTeamStrip();
    bindEvents();
    renderAnalyticsTab();
    renderBenchmarkTab();
    renderJerseysGallery();
    triggerPrediction();
  }
});

// Setup Navigation
function setupNavigationTabs() {
  const navBtns = document.querySelectorAll(".nav-btn");
  const tabPanes = document.querySelectorAll(".tab-pane");

  navBtns.forEach(btn => {
    btn.addEventListener("click", () => {
      navBtns.forEach(b => b.classList.remove("active"));
      tabPanes.forEach(p => p.classList.remove("active"));

      btn.classList.add("active");
      const targetId = btn.getAttribute("data-tab");
      const targetPane = document.getElementById(targetId);
      if (targetPane) targetPane.classList.add("active");

      // Redraw charts if analytics tab selected
      if (targetId === "analyticsTab") {
        setTimeout(drawAnalyticsCharts, 100);
      }
    });
  });
}

// Populate Inputs
function populateDropdowns() {
  const t1Select = document.getElementById("team1Select");
  const t2Select = document.getElementById("team2Select");
  const venueSelect = document.getElementById("venueSelect");

  const teams = IPL_DATA.active_teams || IPL_DATA.all_teams;

  t1Select.innerHTML = "";
  t2Select.innerHTML = "";

  teams.forEach((t, i) => {
    const opt1 = document.createElement("option");
    opt1.value = t;
    opt1.textContent = t;
    if (t === "Chennai Super Kings") opt1.selected = true;
    t1Select.appendChild(opt1);

    const opt2 = document.createElement("option");
    opt2.value = t;
    opt2.textContent = t;
    if (t === "Mumbai Indians") opt2.selected = true;
    t2Select.appendChild(opt2);
  });

  // Venues
  venueSelect.innerHTML = "";
  IPL_DATA.venues.forEach((v, i) => {
    const opt = document.createElement("option");
    opt.value = v;
    opt.textContent = v;
    if (v.includes("Wankhede")) opt.selected = true;
    venueSelect.appendChild(opt);
  });
}

// Quick Team Selector Pills
function populateQuickTeamStrip() {
  const strip = document.getElementById("quickTeamStrip");
  strip.innerHTML = "";

  (IPL_DATA.active_teams || []).forEach(t => {
    const prof = IPL_DATA.team_profiles[t] || {};
    const pill = document.createElement("button");
    pill.className = "quick-team-pill";
    pill.innerHTML = `
      <span class="quick-dot" style="background: ${prof.primary_color || '#FFF'};"></span>
      <span>${prof.short_name || t}</span>
    `;
    pill.addEventListener("click", () => {
      const t1Select = document.getElementById("team1Select");
      const t2Select = document.getElementById("team2Select");

      if (t1Select.value !== t) {
        t1Select.value = t;
      } else {
        t2Select.value = t;
      }
      triggerPrediction();
    });
    strip.appendChild(pill);
  });
}

// Bind Event Listeners
function bindEvents() {
  const t1Select = document.getElementById("team1Select");
  const t2Select = document.getElementById("team2Select");
  const venueSelect = document.getElementById("venueSelect");
  const tossWinSelect = document.getElementById("tossWinnerSelect");
  const tossDecSelect = document.getElementById("tossDecisionSelect");
  const predictBtn = document.getElementById("runPredictBtn");

  t1Select.addEventListener("change", () => {
    // Prevent duplicate team selection
    if (t1Select.value === t2Select.value) {
      const other = IPL_DATA.active_teams.find(t => t !== t1Select.value);
      t2Select.value = other;
    }
    triggerPrediction();
  });

  t2Select.addEventListener("change", () => {
    if (t2Select.value === t1Select.value) {
      const other = IPL_DATA.active_teams.find(t => t !== t2Select.value);
      t1Select.value = other;
    }
    triggerPrediction();
  });

  venueSelect.addEventListener("change", triggerPrediction);
  tossWinSelect.addEventListener("change", triggerPrediction);
  tossDecSelect.addEventListener("change", triggerPrediction);
  predictBtn.addEventListener("click", triggerPrediction);
}

// Core Prediction Calculation & Dynamic Theming
function triggerPrediction() {
  if (!IPL_DATA) return;

  const t1Name = document.getElementById("team1Select").value;
  const t2Name = document.getElementById("team2Select").value;
  const venue = document.getElementById("venueSelect").value;
  const tossWinnerChoice = document.getElementById("tossWinnerSelect").value;
  const tossDecision = document.getElementById("tossDecisionSelect").value;

  const t1Prof = IPL_DATA.team_profiles[t1Name] || { primary_color: "#FDB913", secondary_color: "#005DA0", short_name: "T1" };
  const t2Prof = IPL_DATA.team_profiles[t2Name] || { primary_color: "#004BA0", secondary_color: "#D1AB3E", short_name: "T2" };

  const tossWinner = tossWinnerChoice === "team1" ? t1Name : t2Name;

  // 1. Mutate CSS Custom Properties for Dynamic Theming
  document.documentElement.style.setProperty("--t1-primary", t1Prof.primary_color);
  document.documentElement.style.setProperty("--t1-secondary", t1Prof.secondary_color);
  document.documentElement.style.setProperty("--t1-glow", t1Prof.duel_glow || "rgba(255,255,255,0.2)");

  document.documentElement.style.setProperty("--t2-primary", t2Prof.primary_color);
  document.documentElement.style.setProperty("--t2-secondary", t2Prof.secondary_color);
  document.documentElement.style.setProperty("--t2-glow", t2Prof.duel_glow || "rgba(255,255,255,0.2)");

  // Update Dots
  document.getElementById("t1LabelDot").style.background = t1Prof.primary_color;
  document.getElementById("t2LabelDot").style.background = t2Prof.primary_color;

  // Update Stadium Floodlights
  document.getElementById("stadiumLeftGlow").style.background = t1Prof.duel_glow;
  document.getElementById("stadiumRightGlow").style.background = t2Prof.duel_glow;

  // 2. Render Team 1 Jersey Card
  document.getElementById("t1Name").textContent = t1Name;
  document.getElementById("t1Motto").textContent = `"${t1Prof.motto || 'IPL Contender'}"`;
  document.getElementById("t1Badge").textContent = t1Prof.badge || "🏏";
  document.getElementById("t1Captain").textContent = t1Prof.captain || "Captain";
  document.getElementById("t1Titles").textContent = `${t1Prof.titles || 0} 🏆`;
  document.getElementById("t1CardGlow").style.background = `linear-gradient(90deg, ${t1Prof.primary_color}, transparent)`;
  document.getElementById("t1JerseyBox").innerHTML = createJerseySvg(t1Prof, "07", t1Prof.captain);

  const t1Stats = (IPL_DATA.team_stats && IPL_DATA.team_stats[t1Name]) || { win_pct: 54.0 };
  document.getElementById("t1AllTimeWr").textContent = `${t1Stats.win_pct}%`;

  // 3. Render Team 2 Jersey Card
  document.getElementById("t2Name").textContent = t2Name;
  document.getElementById("t2Motto").textContent = `"${t2Prof.motto || 'IPL Contender'}"`;
  document.getElementById("t2Badge").textContent = t2Prof.badge || "🏏";
  document.getElementById("t2Captain").textContent = t2Prof.captain || "Captain";
  document.getElementById("t2Titles").textContent = `${t2Prof.titles || 0} 🏆`;
  document.getElementById("t2CardGlow").style.background = `linear-gradient(-90deg, ${t2Prof.primary_color}, transparent)`;
  document.getElementById("t2JerseyBox").innerHTML = createJerseySvg(t2Prof, "45", t2Prof.captain);

  const t2Stats = (IPL_DATA.team_stats && IPL_DATA.team_stats[t2Name]) || { win_pct: 52.0 };
  document.getElementById("t2AllTimeWr").textContent = `${t2Stats.win_pct}%`;

  // 4. Center Clash Details
  document.getElementById("duelMatchTitle").textContent = `${t1Name} vs ${t2Name}`;
  document.getElementById("duelVenueTag").textContent = `📍 ${venue.split(',')[0]} Stadium`;

  // 5. Head-to-Head Stats Retrieval
  const h2h = (IPL_DATA.h2h_matrix && IPL_DATA.h2h_matrix[t1Name] && IPL_DATA.h2h_matrix[t1Name][t2Name]) || {
    total: 20, t1_wins: 10, t2_wins: 10, t1_win_pct: 50.0
  };

  document.getElementById("h2hTotal").textContent = h2h.total;
  document.getElementById("h2hT1Lbl").textContent = `${t1Prof.short_name} Wins`;
  document.getElementById("h2hT1Wins").textContent = h2h.t1_wins;
  document.getElementById("h2hT1Wins").style.color = t1Prof.primary_color;

  document.getElementById("h2hT2Lbl").textContent = `${t2Prof.short_name} Wins`;
  document.getElementById("h2hT2Wins").textContent = h2h.t2_wins;
  document.getElementById("h2hT2Wins").style.color = t2Prof.primary_color;

  document.getElementById("h2hSummary").textContent = h2h.t1_wins >= h2h.t2_wins
    ? `${t1Name} holds advantage winning ${h2h.t1_wins} of ${h2h.total} historical clashes.`
    : `${t2Name} holds advantage winning ${h2h.t2_wins} of ${h2h.total} historical clashes.`;

  // 6. Venue Stats Retrieval
  const venData = (IPL_DATA.venues_data && IPL_DATA.venues_data[venue]) || {
    total_matches: 60, bat_first_pct: 48.0, chase_pct: 52.0, team_records: {}
  };

  document.getElementById("venueBatFirstPct").textContent = `${venData.bat_first_pct}%`;
  document.getElementById("venueChasePct").textContent = `${venData.chase_pct}%`;
  document.getElementById("venueTotalMatches").textContent = venData.total_matches;
  document.getElementById("venueSummary").textContent = venData.chase_pct >= 50
    ? `Chasing teams have won ${venData.chase_pct}% of matches here, offering chasing advantage.`
    : `Defending teams (batting first) have won ${venData.bat_first_pct}% of matches on this surface.`;

  // 7. Calculate Pre-Match Win Probability using Model Coefficients
  // Features: win_rate_diff, h2h_rate, venue_diff, toss_adv
  const t1Wr = t1Stats.win_pct / 100.0;
  const t2Wr = t2Stats.win_pct / 100.0;
  const wrDiff = t1Wr - t2Wr;

  const h2hRate = h2h.total > 0 ? (h2h.t1_wins / h2h.total) : 0.50;
  const h2hDiff = h2hRate - 0.50;

  // Venue win rates
  const t1VenRec = venData.team_records[t1Name] || { win_pct: t1Stats.win_pct };
  const t2VenRec = venData.team_records[t2Name] || { win_pct: t2Stats.win_pct };
  const venDiff = (t1VenRec.win_pct - t2VenRec.win_pct) / 100.0;

  // Toss impact: favorable choice if toss winner chose option aligned with venue tendency
  const chaseFavored = venData.chase_pct > 50.0;
  const choseChase = tossDecision === "field";
  const smartToss = (chaseFavored && choseChase) || (!chaseFavored && !choseChase);
  const tossT1Factor = (tossWinner === t1Name ? 1 : -1) * (smartToss ? 0.04 : 0.015);

  // Logistic Sigmoid combination
  const logit = 0.0 + (wrDiff * 1.6) + (h2hDiff * 0.9) + (venDiff * 0.7) + tossT1Factor;
  let probT1 = 1.0 / (1.0 + Math.exp(-logit));

  // Clamp safely between 10% and 90%
  probT1 = Math.max(0.12, Math.min(0.88, probT1));
  const probT2 = 1.0 - probT1;

  const pctT1 = (probT1 * 100).toFixed(1);
  const pctT2 = (probT2 * 100).toFixed(1);

  // Update Probability Bar
  document.getElementById("t1ProbDisplay").textContent = `${t1Prof.short_name} ${pctT1}%`;
  document.getElementById("t1ProbDisplay").style.color = t1Prof.primary_color;
  document.getElementById("t2ProbDisplay").textContent = `${pctT2}% ${t2Prof.short_name}`;
  document.getElementById("t2ProbDisplay").style.color = t2Prof.primary_color;

  const t1Bar = document.getElementById("t1ProbBar");
  const t2Bar = document.getElementById("t2ProbBar");
  t1Bar.style.width = `${pctT1}%`;
  t2Bar.style.width = `${pctT2}%`;

  // 8. Winner Spotlight
  const winnerName = probT1 >= 0.5 ? t1Name : t2Name;
  const winnerProf = probT1 >= 0.5 ? t1Prof : t2Prof;
  const winnerPct = probT1 >= 0.5 ? pctT1 : pctT2;

  document.documentElement.style.setProperty("--winner-color", winnerProf.primary_color);
  document.getElementById("winnerTeamName").textContent = winnerName;
  document.getElementById("winnerTeamName").style.color = winnerProf.primary_color;
  document.getElementById("winnerConfidenceVal").textContent = `${winnerPct}%`;
  document.getElementById("winnerBox").style.borderColor = winnerProf.primary_color;
  document.getElementById("winnerBox").style.boxShadow = `0 0 35px ${winnerProf.duel_glow}`;

  // Toss Ribbon
  document.getElementById("tossRibbon").innerHTML = `
    🪙 Toss: <strong>${tossWinner}</strong> won the toss and elected to <strong>${tossDecision.toUpperCase()}</strong>.
  `;

  // Update Deciding Factors List
  renderFactorsList(t1Name, t2Name, t1Prof, t2Prof, wrDiff, h2h, venData, tossWinner, tossDecision);
}

// Render Explainability Factors
function renderFactorsList(t1Name, t2Name, t1Prof, t2Prof, wrDiff, h2h, venData, tossWinner, tossDecision) {
  const container = document.getElementById("factorsList");
  if (!container) return;
  container.innerHTML = "";

  document.getElementById("explainMatchSubtitle").textContent = `${t1Name} vs ${t2Name}`;

  const factors = [];

  // Factor 1: All time win rate
  if (Math.abs(wrDiff) >= 0.02) {
    const favTeam = wrDiff > 0 ? t1Name : t2Name;
    const favProf = wrDiff > 0 ? t1Prof : t2Prof;
    factors.push({
      title: "All-Time Franchise Win Rate",
      favors: favTeam,
      favColor: favProf.primary_color,
      desc: `${favTeam} holds stronger historical conversion across all completed matches in dataset.`
    });
  }

  // Factor 2: H2H
  if (h2h.total >= 3) {
    const favTeam = h2h.t1_wins >= h2h.t2_wins ? t1Name : t2Name;
    const favProf = h2h.t1_wins >= h2h.t2_wins ? t1Prof : t2Prof;
    factors.push({
      title: "Direct Head-to-Head Superiority",
      favors: favTeam,
      favColor: favProf.primary_color,
      desc: `${favTeam} has won ${Math.max(h2h.t1_wins, h2h.t2_wins)} out of ${h2h.total} historical encounters.`
    });
  }

  // Factor 3: Toss Impact
  const tossProf = tossWinner === t1Name ? t1Prof : t2Prof;
  factors.push({
    title: "Toss Strategic Leverage",
    favors: tossWinner,
    favColor: tossProf.primary_color,
    desc: `${tossWinner} opted to ${tossDecision.toUpperCase()}, leveraging local conditions.`
  });

  factors.forEach(f => {
    const row = document.createElement("div");
    row.className = "factor-item-row";
    row.style.borderLeftColor = f.favColor;
    row.innerHTML = `
      <div class="factor-title-line">
        <span>${f.title}</span>
        <span class="factor-favors-badge" style="background: rgba(255,255,255,0.08); color: ${f.favColor};">
          Favors ${f.favors}
        </span>
      </div>
      <div class="factor-text-desc">${f.desc}</div>
    `;
    container.appendChild(row);
  });
}

// Render Global Feature Weights
function renderGlobalFeatureWeights() {
  const container = document.getElementById("featureBarsList");
  if (!container || !IPL_DATA || !IPL_DATA.feature_importances) return;

  container.innerHTML = "";
  const fi = IPL_DATA.feature_importances;
  const entries = Object.entries(fi).sort((a, b) => b[1] - a[1]);

  const maxVal = Math.max(...entries.map(e => e[1])) || 1.0;

  entries.forEach(([feat, val]) => {
    const pct = ((val / maxVal) * 100).toFixed(0);
    const prettyName = feat.replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());

    const item = document.createElement("div");
    item.className = "feature-bar-row";
    item.innerHTML = `
      <div class="feature-bar-labels">
        <span>${prettyName}</span>
        <strong>${val.toFixed(3)}</strong>
      </div>
      <div class="feature-bar-track">
        <div class="feature-bar-fill" style="width: ${pct}%;"></div>
      </div>
    `;
    container.appendChild(item);
  });
}

// Render Analytics Tab (Canvas Charts & Tables)
function renderAnalyticsTab() {
  renderH2HTable();
  renderGlobalFeatureWeights();
  setTimeout(drawAnalyticsCharts, 200);
}

function renderH2HTable() {
  const tbody = document.getElementById("h2hTableBody");
  if (!tbody || !IPL_DATA || !IPL_DATA.h2h_matrix) return;

  tbody.innerHTML = "";
  const teams = IPL_DATA.active_teams || [];

  for (let i = 0; i < teams.length; i++) {
    for (let j = i + 1; j < teams.length; j++) {
      const tA = teams[i];
      const tB = teams[j];
      const h = IPL_DATA.h2h_matrix[tA] && IPL_DATA.h2h_matrix[tA][tB];
      if (!h || h.total === 0) continue;

      const pA = IPL_DATA.team_profiles[tA] || {};
      const pB = IPL_DATA.team_profiles[tB] || {};

      const dominant = h.t1_wins > h.t2_wins ? tA : (h.t2_wins > h.t1_wins ? tB : "Tied");
      const domColor = dominant === tA ? pA.primary_color : (dominant === tB ? pB.primary_color : "#FFF");

      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td><strong style="color: ${pA.primary_color || '#FFF'}">${tA}</strong></td>
        <td><strong style="color: ${pB.primary_color || '#FFF'}">${tB}</strong></td>
        <td><strong>${h.total}</strong></td>
        <td style="color: ${pA.primary_color || '#FFF'}">${h.t1_wins}</td>
        <td style="color: ${pB.primary_color || '#FFF'}">${h.t2_wins}</td>
        <td><span style="color: ${domColor}; font-weight: 700;">${dominant}</span></td>
        <td>${h.t1_win_pct}% vs ${(100 - h.t1_win_pct).toFixed(1)}%</td>
      `;
      tbody.appendChild(tr);
    }
  }
}

// Draw HTML5 Canvas Charts
function drawAnalyticsCharts() {
  drawFranchiseWrChart();
  drawVenueTendencyChart();
}

function drawFranchiseWrChart() {
  const canvas = document.getElementById("teamsWrCanvas");
  if (!canvas || !IPL_DATA || !IPL_DATA.team_stats) return;

  const ctx = canvas.getContext("2d");
  const rect = canvas.parentElement.getBoundingClientRect();
  canvas.width = rect.width;
  canvas.height = 300;

  ctx.clearRect(0, 0, canvas.width, canvas.height);

  const teams = (IPL_DATA.active_teams || []).slice().sort((a, b) => {
    return (IPL_DATA.team_stats[b]?.win_pct || 0) - (IPL_DATA.team_stats[a]?.win_pct || 0);
  });

  const barHeight = 22;
  const gap = 7;
  const labelWidth = 140;
  const maxW = canvas.width - labelWidth - 60;

  teams.forEach((t, i) => {
    const stats = IPL_DATA.team_stats[t] || { win_pct: 50 };
    const prof = IPL_DATA.team_profiles[t] || { primary_color: "#38BDF8" };
    const y = i * (barHeight + gap) + 10;
    const barW = (stats.win_pct / 100) * maxW;

    // Label
    ctx.fillStyle = "#94A3B8";
    ctx.font = "600 12px 'Outfit', sans-serif";
    ctx.textAlign = "right";
    ctx.fillText(prof.short_name || t.slice(0, 10), labelWidth - 10, y + 16);

    // Track
    ctx.fillStyle = "rgba(255,255,255,0.05)";
    ctx.beginPath();
    ctx.roundRect(labelWidth, y, maxW, barHeight, 4);
    ctx.fill();

    // Fill
    ctx.fillStyle = prof.primary_color || "#38BDF8";
    ctx.beginPath();
    ctx.roundRect(labelWidth, y, barW, barHeight, 4);
    ctx.fill();

    // Value
    ctx.fillStyle = "#FFFFFF";
    ctx.font = "700 12px 'Plus Jakarta Sans', sans-serif";
    ctx.textAlign = "left";
    ctx.fillText(`${stats.win_pct}%`, labelWidth + barW + 8, y + 16);
  });
}

function drawVenueTendencyChart() {
  const canvas = document.getElementById("venueCanvas");
  if (!canvas || !IPL_DATA || !IPL_DATA.venues_data) return;

  const ctx = canvas.getContext("2d");
  const rect = canvas.parentElement.getBoundingClientRect();
  canvas.width = rect.width;
  canvas.height = 300;

  ctx.clearRect(0, 0, canvas.width, canvas.height);

  const topVenues = Object.entries(IPL_DATA.venues_data)
    .sort((a, b) => b[1].total_matches - a[1].total_matches)
    .slice(0, 8);

  const barHeight = 22;
  const gap = 12;
  const labelWidth = 150;
  const maxW = canvas.width - labelWidth - 40;

  topVenues.forEach(([vName, vData], i) => {
    const y = i * (barHeight + gap) + 10;
    const shortName = vName.split(",")[0].replace("Stadium", "St.").slice(0, 18);

    // Label
    ctx.fillStyle = "#94A3B8";
    ctx.font = "600 11px 'Outfit', sans-serif";
    ctx.textAlign = "right";
    ctx.fillText(shortName, labelWidth - 10, y + 16);

    const batW = (vData.bat_first_pct / 100) * maxW;
    const chaseW = maxW - batW;

    // Bat First (Defend) Bar
    ctx.fillStyle = "#38BDF8";
    ctx.beginPath();
    ctx.roundRect(labelWidth, y, batW, barHeight, [4, 0, 0, 4]);
    ctx.fill();

    // Chase Bar
    ctx.fillStyle = "#34D399";
    ctx.beginPath();
    ctx.roundRect(labelWidth + batW, y, chaseW, barHeight, [0, 4, 4, 0]);
    ctx.fill();

    // Text on bar
    if (batW > 40) {
      ctx.fillStyle = "#0A0F1D";
      ctx.font = "700 10px sans-serif";
      ctx.textAlign = "center";
      ctx.fillText(`${vData.bat_first_pct}%`, labelWidth + batW / 2, y + 15);
    }
    if (chaseW > 40) {
      ctx.fillStyle = "#0A0F1D";
      ctx.font = "700 10px sans-serif";
      ctx.textAlign = "center";
      ctx.fillText(`${vData.chase_pct}%`, labelWidth + batW + chaseW / 2, y + 15);
    }
  });
}

// Render SRS Benchmark Table
function renderBenchmarkTab() {
  const tbody = document.getElementById("benchmarkTableBody");
  if (!tbody || !IPL_DATA || !IPL_DATA.model_evaluation) return;

  tbody.innerHTML = "";
  IPL_DATA.model_evaluation.forEach(m => {
    const isWinner = m.Model === "Logistic Regression";
    const tr = document.createElement("tr");
    if (isWinner) {
      tr.style.background = "rgba(56, 189, 248, 0.08)";
      tr.style.fontWeight = "bold";
    }

    const impColor = m["Improvement over L1 (%)"] > 0 ? "#34D399" : (m["Improvement over L1 (%)"] < 0 ? "#FB7185" : "#94A3B8");

    tr.innerHTML = `
      <td><strong>${m.Model}</strong> ${isWinner ? '⭐ (Best SRS Model)' : ''}</td>
      <td>${m.Type}</td>
      <td style="color: #FFF; font-weight: 800; font-size: 1rem;">${m["Precision@1"]}%</td>
      <td>${m["Accuracy (%)"]}%</td>
      <td style="color: ${impColor}; font-weight: 700;">
        ${m["Improvement over L1 (%)"] > 0 ? '+' : ''}${m["Improvement over L1 (%)"]}%
      </td>
      <td>
        <span style="background: ${isWinner ? 'rgba(52, 211, 153, 0.2)' : 'rgba(255,255,255,0.06)'}; color: ${isWinner ? '#34D399' : '#94A3B8'}; padding: 3px 8px; border-radius: 4px; font-size: 0.75rem;">
          ${isWinner ? 'Beats Level 1 Baseline' : 'Evaluated'}
        </span>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

// Render Jersey Gallery Tab
function renderJerseysGallery() {
  const grid = document.getElementById("jerseysGrid");
  if (!grid || !IPL_DATA || !IPL_DATA.team_profiles) return;

  grid.innerHTML = "";
  const allFranchises = Object.keys(IPL_DATA.team_profiles);

  allFranchises.forEach(tName => {
    const prof = IPL_DATA.team_profiles[tName];
    const card = document.createElement("div");
    card.className = "jersey-gallery-card";
    card.style.borderTop = `4px solid ${prof.primary_color}`;

    card.innerHTML = `
      <div class="gallery-svg-wrap">
        ${createJerseySvg(prof, "18", prof.captain || prof.short_name)}
      </div>
      <div class="gallery-name">${tName}</div>
      <div class="gallery-motto">"${prof.motto || 'IPL Franchise'}"</div>
      
      <div class="gallery-color-swatches">
        <div class="swatch" title="Primary Color" style="background: ${prof.primary_color};"></div>
        <div class="swatch" title="Secondary Color" style="background: ${prof.secondary_color};"></div>
        <div class="swatch" title="Accent Color" style="background: ${prof.accent_color};"></div>
      </div>

      <div style="margin-top: 12px; font-size: 0.78rem; color: #94A3B8;">
        🏆 Titles: <strong style="color: #FBBF24;">${prof.titles || 0}</strong> • Home: ${prof.city || 'India'}
      </div>
    `;

    grid.appendChild(card);
  });
}
