# Project Map — Ottopia Robot Path Tracker

> Purpose: orient any reader quickly. Concrete only. Evidence labelled. Inferences labelled.
> Last built: 2026-04-18 from raw project files.

---

## 1. Project Type

**Competitive robotics challenge** (scored simulation, single-submission leaderboard).
Subtype: **autonomous path-following controller** with obstacle avoidance, run inside a browser-based simulator.

Not a research paper. Not a product. It is a **score-optimization engineering challenge** with a fixed API and fixed scoring model.

---

## 2. Project Goal

Write a JavaScript controller that maximizes score across 3 official tracks:

| Track | Tests | Max score |
|-------|-------|-----------|
| S-Curve | curve tracking, smoothness | 2400 |
| Figure-ish (bowtie) | branch disambiguation, loop handling | 2400 |
| Grand Prix | long-run stability, 2 obstacles | 2400 |

**Total max: 7200**. Final submission: **7060 / 7200** (98.1%).

Hard constraint: zero collisions (each hit = −600, game-over level penalty).

---

## 3. Major Subsystems

### P1 — Reference Generation
- Project current pose onto path (windowed nearest-index search)
- Compute lookahead point at speed-adaptive distance ahead
- Handle cyclic wrap on closed-loop tracks
- Handle closed vs open track detection (loop closure distance + isLoop8 bowtie heuristic)

### P2 — Tracking & Actuation
- EMA pose filter (betaHeading, betaPos, betaSpeed)
- Hybrid steering law: `steer = kH·headingErr + kPH·d(headingErr)/dt + kCT·crossTrackErr`
- Slew rate limiter on steering (`maxSteerStep`)
- Turn-aware speed scheduler (`kTurnSlow`, `vMaxCap`, `kV`, `kLookSpeed`)
- Per-track CFG override merged at runtime via `applyTrackCFG()`

### P3 — Obstacle Avoidance State Machine
- States: `path → detour → rejoin → path`
- Corridor predicate: obstacle blocks if within `corridorHalfWidth` of heading
- Side lock per obstacle pass (no side flip mid-detour)
- Blend rejoin target between path and detour endpoint (`detourPathBlend`)
- Safety floors: `bypassMinScale=0.65` (F-ish), `maxLateralFromPath=1.7`, `safetyMargin=0.40`

### Automation Layer (Python + Playwright)
- Headless Chromium browser automation via Playwright
- Inject JS controller → run simulator → scrape DOM scores
- Append-only experiment log (`progress.md`, `*_results.json`, `*_results.md`)
- Auto-patch CFG between experiments (restore baseline after each run)
- Auto-commit KEEPs to git

---

## 4. Technical Stack

| Layer | Technology | Evidence |
|-------|-----------|---------|
| Controller | JavaScript (ES module) | `agent_controller_pidff.js` |
| Simulator | Browser-hosted (GitHub Pages) | URL in `context.md` |
| DOM automation | Python + Playwright | `run_pidff.py`, `overnight_run.py` |
| Score scraping | DOM query: `.rr-val` elements | `context.md` Bug 1 description |
| Experiment tracking | Markdown + JSON append | `progress.md`, `run_pidff_results.json` |
| Version control | Git (auto-commit per KEEP) | `.git/` directory present |
| Analysis | Python (`analyze_results.py`, `diag_*.py`) | file listing |

**No ML frameworks. No Optuna. No cloud.** Pure engineering + hill-climbing.

---

## 5. Key Artifacts and What They Contain

| File | What it contains | Status |
|------|-----------------|--------|
| `agent_controller_pidff.js` | **Submitted controller** — all 3 track overrides, final params, full P1/P2/P3 | ⭐ Authoritative |
| `run_pidff_results.md` | Complete experiment table (PIDFF-A through PIDFF-BN, 369 experiments) | ⭐ Authoritative |
| `run_pidff_results.json` | Same data, machine-readable (293 KB) | ⭐ Authoritative |
| `lessons.md` | Locked params, sweet spots, bug history, architecture rules | ⭐ Gold source |
| `context.md` | Full session briefing at 7040 — includes CFG state, all bugs, all KEEPs | ⭐ Best single read |
| `Ottopia_PRD.md` | Scoring model, API contract, track descriptions, requirements | ⭐ Spec source |
| `overnight_results.md` | P4 overnight series, 158 experiments, 16 KEEPs | Historical |
| `rerun_fgp_results.md` | Overnight 2.0, 150 experiments (collision-clean re-run) | Historical |
| `followup_results.md` | S-Curve focused followup, 5 KEEPs | Historical |
| `run_pidff.py` | Main experiment runner (100 KB) — handles patching, running, logging | Infrastructure |
| `scores_log.json` | High-level score trajectory: baseline 6891 → experiments → best 6950 | Quick overview |
| `future_upgrades.md` | PID-FF upgrade spec: 4 code-level ideas, expected gains | Forward-looking |
| `progress.md` | Append-only log of ALL experiments across all sessions | Chronicle |

**Note:** `context.md` was last updated at score 7040 (2026-04-08). The final 7060 gain happened later and is captured only in `run_pidff_results.md` (experiments PIDFF-BI through PIDFF-BN).

---

## 6. What Appears Implemented vs Not Implemented

### ✅ Fully Implemented & Verified
- Pure pursuit / geometric path following (P1)
- EMA filtering on pose inputs (P2)
- Hybrid steering PD law with cross-track term (P2)
- Slew rate limiter on steering (P2)
- Turn-aware speed scheduling (P2)
- Obstacle avoidance state machine with side-lock (P3)
- Per-track CFG override architecture
- isLoop8 bowtie detection (Figure-ish vs Grand Prix)
- Terminal stop logic for open tracks (S-Curve)
- Headless automation runner with collision detection
- 369-experiment PIDFF tuning campaign

### ❌ Proposed But Not Implemented (from `future_upgrades.md`)
- Curvature-adaptive lookahead (idea 1) — *was tried manually as kCurv=2.0, caused −141 pts; the full dynamic version was not attempted*
- Pre-emptive speed scheduling / look-ahead braking (idea 2)
- Heading integral I-term (idea 3) — *kIH partially tried in some PIDFF experiments; full I-term not cleanly isolated*
- Steering feed-forward from path curvature (idea 4)
- MPC controller (`agent_controller_mpc.js` exists but appears experimental, not tuned)
- Hybrid controller (`agent_controller_hybrid.js` exists, not submitted)

### ⚠️ Partial / Ambiguous
- `kIH` appears in PIDFF experiments (e.g., PIDFF-AD1: kIH=0.02 KEEP on S-Curve) — the I-term **is** partially implemented and some values were KEEPed. But it is not the full integral from `future_upgrades.md`.
- `cheat_case.js` — 63 KB, purpose unclear. May be an experimental or over-fitted rig.

---

## 7. Weak Points

| Weak point | Evidence | Risk |
|-----------|---------|------|
| **Collision detection was broken for ~150 experiments** | Bug 1 in `context.md` — `.result-summary` never contains "collision" | High: 7 false KEEPs entered the params table before Overnight 2.0 cleaned them |
| **Run-to-run variance ±5–10 pts** | Stated in `context.md` and `lessons.md` | Means single-point gains (<15 pts) are statistically uncertain |
| **Score plateau reached via params** | "CFG tuning 100% exhausted, 165 experiments" | Final 7060 required code-level change (kPH=0.03); more gains need architecture changes |
| **Figure-ish false loop detection** | Bug 3 in `context.md` | Fixed, but reveals fragility of geometric track detection |
| **No score noise model** | ±5–10 pts stated but no formal test of variance across identical runs | Cannot know true confidence interval of any single KEEP |
| **S-Curve obstacle params all frozen** | "every detourPathBlend/bypassMinScale exp on S-Curve → COLLISION" | Very narrow safe corridor for the S-Curve obstacle — any obstacle code change is high-risk |
| **No unit tests for controller logic** | `_test_collision_fix.py` and `_test_fgp.py` exist but are small | Core steering math and state machine untested |

---

## 8. Where Theory / Physics / Math Is Central

| Area | Concepts | Where it appears |
|------|---------|-----------------|
| **Pure pursuit geometry** | Lookahead circle, arc to target, heading error, cross-track error | P1 `computeLookaheadPoint`, P2 steering law |
| **EMA / low-pass filtering** | Exponential moving average α, frequency response, lag vs noise tradeoff | `betaHeading`, `betaPos`, `betaSpeed`, `throttleAlpha`, `alphaOffset` |
| **PD control** | Proportional + derivative on heading error, stability, gain tuning | `kH`, `kPH`, `kCT` |
| **Slew rate limiting** | Rate-of-change cap, its interaction with upstream smoothing | `maxSteerStep`, ordering of EMA before limiter (critical — Bug context) |
| **Curvature** | Path curvature from waypoints, lookahead radius, arc geometry | Proposed in `future_upgrades.md`, attempted manually with wrong direction |
| **Obstacle corridor geometry** | Half-width corridor, lateral clearance, detour arc radius | `corridorHalfWidth`, `bypassMinScale`, `maxLateralFromPath` |
| **Score formula** | Accuracy (cross-track RMS), smoothness (steering jerk), progress (coverage %), bonus | `Ottopia_PRD.md` — central to every decision |
| **Feed-forward control** | Open-loop curvature prediction, PID vs PID-FF tradeoff | `future_upgrades.md` — not yet implemented |

**Key ordering insight** (confirmed experimentally): EMA → rate-limiter, not rate-limiter → EMA. Reversing it causes collision. This is a real control systems ordering fact.

---

## 9. Where Decisions / Tradeoffs Are Central

| Decision | Options considered | Chosen | Why |
|---------|-------------------|--------|-----|
| **Architecture: single config vs per-track** | Global CFG only vs `CFG_TRACK_OVERRIDES` | Per-track overrides | Tracks have fundamentally different geometry; global params hit conflicting optima |
| **Steering smoothing: EMA alpha** | 0.35 (default) → lower | 0.25 (`alphaOffset=−0.10`) | Lower = smoother steering = +smoothness AND +accuracy simultaneously |
| **Throttle responsiveness** | 0.30 → higher | 0.60 | More responsive speed = better curve tracking |
| **Loop detection: Figure-ish vs GP** | Closure distance alone | Closure + `isLoop8` (any segment within 2.5 m of start) | Simple closure distance misclassified Figure-ish as GP due to bowtie geometry |
| **Obstacle bypass width** | Reduce for accuracy | Keep floors (`bypassMinScale≥0.65`) | Every reduction below floor caused collision — geometric constraint, not tunable |
| **Collision detection method** | `.result-summary` text | `vals.length > 4` OR `pageText.includes('COLLISION')` | DOM text never contained "collision" — the penalty appears as a 5th `.rr-val` element |
| **When to stop on loop tracks** | After N laps / by `nearestIndex` / never | `nearestIndex >= len−2 AND startDist < 2.5` for Figure-ish only | Stopping too early loses 400-pt bonus; stopping based on index avoids false triggers at crossing |
| **Code-level vs param-level gains** | More param tuning | Move to code (PID-FF) | Param space exhausted at 7040; remaining 160 pts requires architectural improvement |

---

## 10. Study Documents to Prioritize First

Recommended order for deep understanding AND interview defense:

| Priority | Document | Why |
|---------|---------|-----|
| 1 | `context.md` | Complete single-source briefing: architecture, bugs, all KEEPs, final CFG at 7040 |
| 2 | `Ottopia_PRD.md` | Score formula, API, track stress points — needed to understand every decision |
| 3 | `lessons.md` | Distilled truth: what works, what fails, what is locked and why |
| 4 | `run_pidff_results.md` (tail) | The final 7060 gain (PIDFF-BL14) and the end-of-project state |
| 5 | `future_upgrades.md` | The PID-FF upgrade — tests understanding of feed-forward control theory |
| 6 | `05_study_docs/03_physics_and_concepts.md` | Fill this from above; central to "explain the math" interview questions |
| 7 | `05_study_docs/04_design_decisions_and_alternatives.md` | Fill from Section 9 above; central to "why did you choose X" questions |
| 8 | `05_study_docs/07_interview_traps_and_weak_points.md` | Fill last; covers what you cannot answer and how to handle it |

---

## Contradictions / Inconsistencies Found

| Item | Conflict |
|------|---------|
| `context.md` says score is 7040, `README.md` says 7060 | `context.md` was last updated at the 7040 milestone; 7060 was reached later via PIDFF-BL14 in `run_pidff_results.md`. No contradiction — just a staleness gap. |
| `scores_log.json` shows best=6950 (H10) | This was the manual session best; the full automated campaign (7060) was not backfilled into `scores_log.json`. |
| `agent_controller_test.js` listed in `context.md` as "main controller" | At time of writing it was. The final submission is `agent_controller_pidff.js`. These are likely the same lineage with pidff being the renamed final version. |
| First `rerun_fgp` run had 7 false KEEPs | Collision detection bug (Bug 1). Re-run in Overnight 2.0 clean. All false KEEPs reversed or confirmed invalid. |
