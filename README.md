# Arrakis Pulse — The Spice & Sand Protocol

**Arrakis Pulse** is a deterministic **Desert Digital Twin and Resource Intelligence System** built with Python, Flask, NumPy, SQLite, HTML, CSS, and vanilla JavaScript. It models a fictional 20×20 desert sector, simulates rule-based seismic threat propagation and decay, ranks spice extraction sites under water and safety constraints, and compares counterfactual mission strategies (**Extract Now**, **Wait**, and **Relocate**) from identical starting conditions.

> **Simulation Disclaimer:** All terrain, spice density, seismic disturbance, threat propagation, water consumption, and harvest yield calculations are **fictional, deterministic, rule-based simulations** created for educational and hackathon demonstration purposes. Arrakis Pulse does **not** perform real-world sandworm prediction, scientific physics modeling, machine learning, A* pathfinding, or blockchain/ledger persistence.

---

## Problem Statement & Proposed Solution

Operating in a harsh, shifting desert requires balancing high-value resource extraction against limited water reserves and evolving ground hazards. Picking the richest spice deposit blindly can exhaust water reserves or expose crews to rising seismic threat.

**Arrakis Pulse** addresses this by uniting four transparent, deterministic backend modules behind a single interactive command-centre dashboard:

1. **Desert Digital Twin** — Generates a reproducible 20×20 seeded grid with four terrain types, spatially clustered spice deposits, a safe low-spice base camp, and spaced extraction sites.
2. **Seismic Threat Forecasting** — Evolves baseline seismic disturbances synchronously across neighbouring tiles with terrain-dependent conductivity and decay, exposing per-cell plain-English explanations and numeric forecasts.
3. **Intelligent Extraction Planner** — Scores every extraction site deterministically using yield, threat exposure, approximate straight-line corridor travel, and water consumption, flagging infeasible sites with exact reasons.
4. **Counterfactual Mission Comparison** — Evaluates **Extract Now**, **Wait**, and **Relocate** from the exact same initial terrain and constraints, adding realistic standby water costs for waiting and explaining why the winning strategy outperforms alternatives.

---

## Main Features

- **Deterministic Desert Digital Twin:** Seeded 20×20 SVG map (`open_desert`, `dunes`, `rocky`, `hazardous`) with diagonal hazard hatching, clickable cells, keyboard navigation (Arrow keys + Enter/Space), and instant Base Camp / Extraction Site jumps.
- **Spice Distribution Heatmap:** Sequential color ramp driven by maximum Gaussian hotspot contributions (avoiding artificial `100.0` clipping plateaus), viewable in **Terrain**, **Spice Heatmap**, **Combined** (default), and **Threat** modes.
- **Seismic Threat Forecasting:** Synchronous 4-neighbour diffusion + decay model with Safe / Caution / Danger zones, current-step explainability breakdown (`retained_threat`, `neighbour_inflow`, `source_contribution`, `terrain_conductivity`, `clipped_amount`), and compact simulated forecast timeline pills.
- **Intelligent Extraction Planner:** Config-driven weighted scoring (`0.45` yield, `0.30` safety, `0.15` travel, `0.10` water), adjustable constraints (**Water Budget**, **Max Threat**, **Min Spice**), hazardous-corridor warnings, infeasible-site reason lists, and an emerald recommendation halo on the SVG map.
- **Counterfactual Mission Comparison:** Side-by-side **Extract Now**, **Wait (+N steps)**, and **Relocate** cards with standby water accounting, honest threat-trend labels (`improved`, `flat`, `worsened`), deltas vs. baseline, resource efficiency (`yield / WU`), and zero-dependency pure SVG/CSS charts using separate scales for water and spice yield.

---

## Technology Stack

- **Backend:** Python, Flask (`>=3.0,<4.0`), NumPy (`>=2.0,<3.0`)
- **Frontend:** HTML5, CSS3, vanilla JavaScript (ES modules), inline SVG map & charts
- **Persistence:** SQLite via Python's built-in `sqlite3` (connection lifecycle and schema initialization wired; no feature tables required yet)
- **Testing:** `pytest` (`>=8.0,<9.0`) and `node --check` for JS syntax validation
- **Offline-Safe:** Zero external CDNs, frontend frameworks, or runtime API keys required

---

## Architecture Overview

Arrakis Pulse follows a **modular monolith** architecture:

- **`app/services/`** owns all simulation, threat forecasting, extraction planning, scenario orchestration, and comparison logic in pure Python/NumPy with **zero Flask imports**.
- **`app/api/`** contains thin Flask Blueprints that validate query parameters, forward configuration from `config.py`, call services, and return consistent JSON (`400` on invalid input, clean `500` on internal errors).
- **`app/templates/` & `app/static/`** form an API-driven UI with **zero duplicated backend math**.

```text
arrakis-pulse/
├── AGENTS.md                       # Permanent development rules & workflow
├── README.md                       # Project documentation
├── requirements.txt                # Python dependencies (Flask, NumPy, pytest)
├── .gitignore                      # Ignores venv, caches, SQLite DBs, .env, *.zip
├── config.py                       # Central configuration & simulated defaults
├── run.py                          # Local Flask entry point (127.0.0.1:5000)
├── app/
│   ├── __init__.py                 # Flask app factory & Blueprint registration
│   ├── database.py                 # SQLite connection management & schema init hook
│   ├── api/
│   │   ├── __init__.py
│   │   ├── health.py               # GET /api/health
│   │   ├── terrain.py              # GET /api/terrain
│   │   ├── threat.py               # GET /api/threat
│   │   ├── extraction.py           # GET /api/extraction/plan
│   │   └── scenarios.py            # GET /api/scenarios/compare
│   ├── services/
│   │   ├── __init__.py
│   │   ├── simulation_engine.py    # Seeded 20x20 terrain & spice generator
│   │   ├── threat_engine.py        # Rule-based seismic propagation & forecast
│   │   ├── optimizer.py            # Extraction site scoring & feasibility planner
│   │   ├── scenario_service.py     # Counterfactual scenario orchestration
│   │   └── comparison_service.py   # Strategy comparison, deltas & winner selection
│   ├── templates/
│   │   └── index.html              # Single-page command-centre dashboard
│   └── static/
│       ├── css/
│       │   └── styles.css          # Arrakis dark theme & responsive layout
│       └── js/
│           ├── api.js              # Fetch wrappers with AbortSignal support
│           ├── map.js              # Reusable 20x20 SVG grid & overlays
│           ├── charts.js           # Offline-safe pure SVG/CSS comparison charts
│           └── main.js             # UI state, controls & safe DOM updates
├── data/
│   ├── assumptions.md              # Documented formulas, constants & limitations
│   └── arrakis_pulse.db            # Runtime SQLite database (gitignored)
└── tests/
    ├── test_health.py
    ├── test_terrain.py
    ├── test_threat.py
    ├── test_threat_api.py
    ├── test_optimizer.py
    ├── test_extraction_api.py
    ├── test_scenarios.py
    └── test_scenarios_api.py
```

---

## Windows Setup & Installation

From Windows PowerShell:

```powershell
cd C:\Users\Admin\.gemini\antigravity\scratch\arrakis-pulse
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Run the Application

```powershell
.\.venv\Scripts\python.exe run.py
```

Open **http://127.0.0.1:5000/** in your browser (press `Ctrl+F5` after updates to bypass cached assets).

> **Note:** `run.py` launches Flask's local development server with `debug=True`. Do not expose the debug server directly to the public internet.

### Run Automated Tests

```powershell
# Complete Python test suite (172 tests)
.\.venv\Scripts\python.exe -m pytest -v

# Optional JavaScript syntax checks (requires Node.js)
node --check app/static/js/api.js
node --check app/static/js/charts.js
node --check app/static/js/map.js
node --check app/static/js/main.js
```

---

## API Endpoints

| Method | Endpoint | Purpose | Key Query Parameters |
| --- | --- | --- | --- |
| `GET` | `/` | Serves the Arrakis Pulse dashboard HTML | None |
| `GET` | `/api/health` | Verifies Flask server status and SQLite connectivity | None |
| `GET` | `/api/terrain` | Returns deterministic 20×20 terrain grid, spice densities, base camp, and extraction sites | `seed` (`0..2147483647`) |
| `GET` | `/api/threat` | Returns current-step threat grid with per-cell explanations plus compact simulated forecasts | `seed`, `step` (`0..50`), `forecast_steps` (`1..20`), `step + forecast_steps <= 50` |
| `GET` | `/api/extraction/plan` | Ranks extraction sites deterministically and recommends the best feasible site | `seed`, `step` (`0..49`), `water_budget` (`1..1000`), `max_threat` (`0..100`), `min_spice` (`0..100`) |
| `GET` | `/api/scenarios/compare` | Compares **Extract Now**, **Wait**, and **Relocate** under identical initial conditions | `seed`, `step` (`0..48`), `wait_steps` (`1..20`), `step + wait_steps <= 49`, `water_budget`, `max_threat`, `min_spice` |

---

## Simulation Assumptions & Limitations

See [data/assumptions.md](data/assumptions.md) for the complete formula and constant reference. Key limitations:

- **Reproducibility scope:** Identical seeds produce identical terrain only under the same `generator_version` (`1.1.0`) and `numpy_version` (`2.5.5` in the verified environment).
- **Approximate travel cost:** Extraction planning uses straight-line Manhattan corridor sampling, **not** A* pathfinding. Hazardous tiles along the corridor trigger explicit warnings instead of being routed around.
- **Fictional threat physics:** The seismic threat engine is a deterministic diffusion/decay cellular rule set, not real-world geology, sandworm ecology, or ML.
- **Stateless runtime:** Endpoints regenerate deterministically from `seed` and `step`; SQLite connection management is in place for future persistence features (such as mission logs or a tamper-evident ledger), which are **not** active in this version.

---

## Short Demo Walkthrough (`seed = 2026`)

1. **Open `http://127.0.0.1:5000/`** — Default **seed `2026`** loads in **Combined** view showing Base Camp `B` at `(1, 15)` (`rocky`, low spice `0.1`), Extraction Sites `S1` `(15, 5)`, `S2` `(15, 17)`, and `S3` `(0, 0)`, with an emerald halo highlighting recommended `S1`.
2. **Toggle map views** — Switch across **Terrain**, **Spice Heatmap**, **Combined**, and **Threat**. Click any cell (or use Arrow keys + Enter/Space) to inspect terrain, spice, traversal cost, seismic activity, and threat explanation breakdown.
3. **Preview simulated forecast** — In **Threat** view, click **`+1`** to inspect propagation and decay, then click a dashed **Forecast** pill to show the clearly labeled simulated forecast overlay and banner. Click **Back to Current** to return to full explanations.
4. **Test water constraint trade-off** — In **Extraction Intelligence**, change **Water Budget (WU)** from `100` to **`85`** and click **Update Plan**. Notice the recommendation flips from `SITE-1` (`92.51 WU`, now infeasible) to **`SITE-2`** (`72.10 WU`), and the emerald map halo moves to `S2`.
5. **Test all-infeasible state** — Set **Water Budget (WU)** to **`20`** and click **Update Plan**. Both **Extraction Intelligence** and **Mission Comparison** clearly recommend holding deployment with exact failure reasons. Click **Reset Defaults** to restore `100 / 60 / 20`.
6. **Compare mission strategies** — In **Mission Comparison**, inspect **Extract Now** (`82.05`), **Wait (+3 steps)** (`81.42`, `+6.0 WU` standby water, `Threat worsened +0.10`), and **Relocate** (`SITE-2`, `81.08`, higher resource efficiency `0.890 / WU`), alongside separate-scale SVG charts for score, threat, water, and spice yield.
