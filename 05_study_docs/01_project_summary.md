# 01 — Project Summary

> **Purpose:** Complete concise account of what was built, what was tried, and what was achieved.
> Suitable for a technical reader who needs to understand the project in 10 minutes.

---

## Problem Statement

The Ottopia Robot Path Tracker Challenge requires writing a JavaScript controller that runs inside
a browser-based simulator. The controller is called every ~50 ms and must command a robot to follow
a reference path as accurately and smoothly as possible while avoiding obstacles.

### Inputs (per control tick)
- `path` — array of `{x, y}` waypoints (meters, ground truth, no noise)
- `pose` — `{x, y, heading, speed}` — **noisy** — true state not directly observable
- `lookaheadDist`, `vMax`, `kSteering` — API parameters (mostly overridden internally)
- `obstacles` — array of `{x, y, r}` (meters, static, ground truth)

### Outputs (per control tick)
- `steering` — normalized [-1, 1]
- `throttle` — normalized [-1, 1]

### Constraints
- Controller must be a **single JavaScript file** (no imports, no build step)
- Runs in a browser simulator — no access to internal physics model
- Evaluation is automated via Playwright DOM scraping

### Scoring

| Component | Max per track | Max total (3 tracks) | Notes |
|-----------|--------------|---------------------|-------|
| Accuracy | 900 | 2700 | Avg distance from path centerline |
| Progress | 700 | 2100 | Distance covered along path |
| Smoothness | 400 | 1200 | Inverse of steering command variance |
| Completion bonus | 400 | 1200 | Awarded for reaching path endpoint |
| **Total** | **2400** | **7200** | |
| Collision penalty | -600 | per hit | Added as 5th DOM element |

Progress (700) and bonus (400) are maximally achievable — the real contest is accuracy vs. smoothness.

---

## Approach Summary

### Final Approach: Pure Pursuit + PD Steering + Per-Track CFG + EMA Signal Chain

A pure pursuit reference generator computes a speed-adaptive lookahead target on the path.
A PD steering law converts heading error and cross-track error to a steering command.
An EMA filter followed by a rate limiter smooths the output before it reaches the actuator.
Each of 3 tracks has its own configuration override, applied after track classification from path geometry.

### Why This Approach

- **Pure pursuit** is geometrically correct for curved path following — the lookahead target implicitly
  encodes curvature without requiring an explicit curvature signal.
- **PD law** damps oscillation around the path without requiring an integrator (no windup risk).
- **Per-track CFG** resolves conflicting parameter optima across tracks — no single value satisfies all three.
- **Hill-climbing search** is safe under hard collision floors — global optimizers would propose
  unsafe parameter values that trigger -600 penalties.

---

## What Was Tried

| Approach | Status | Peak score | Why abandoned / kept |
|----------|--------|-----------|----------------------|
| Single universal config (pure pursuit + PD) | Abandoned | 6963 | Per-track optima conflict — kH=1.60 for S-Curve but 1.25 for Figure-ish |
| Per-track CFG architecture | **Kept** | 7060 | Resolved track conflicts cleanly; +97 pts over universal config |
| curvature-adaptive lookahead (kCurv=2.0) | Abandoned | -141 pts | Pure pursuit needs LONGER lookahead on curves — opposite of intuition |
| 2nd EMA placed after rate limiter | Abandoned | COLLISION | Too much lag on fast maneuvers — Grand Prix collision |
| Speed-dependent alphaOffset | Abandoned | -22 pts | Fixed alpha=0.25 already optimal; variation adds noise |
| MPC controller (agent_controller_mpc.js) | Prototype only | Not submitted | Requires dynamics model; too hard to tune with noisy inputs in browser environment |
| Bypass parameter tightening (safetyMargin, bypassMinScale) | Abandoned | COLLISION | Obstacle geometry defines a physical minimum — cannot reduce |
| forwardWindow / backWindow tuning (FW batch) | Abandoned | 0 KEEPs | forwardWindow=15 is the minimum safe on Figure-ish bowtie crossover |
| betaSpeed on S-Curve | Abandoned | -83 pts | Never set betaSpeed on S-Curve in any direction |
| PIDFF series | **Submitted** | **7060** | Final 20-pt gain beyond 7040; kPH reduction on Figure-ish + smoothness improvements |

---

## Final Results

| Metric | Value |
|--------|-------|
| **Final score** | **7060 / 7200 (98.1%)** |
| S-Curve | acc=888, sm=374, prog=700, bonus=400 → **2362** |
| Figure-ish | acc=872, sm=378, prog=700, bonus=400 → **2350** |
| Grand Prix | acc=871, sm=377, prog=700, bonus=400 → **2348** |
| Remaining gap | 140 pts (acc: ~54, sm: ~86) |
| Baseline score (day 1) | 6891 |
| Total gain | **+169 pts** across all sessions |
| Experiments run | **369 total** (165 CFG + 150 Overnight 2.0 + PIDFF series) |
| Winning experiment | PIDFF-BL14 — Figure-ish kPH=0.03 — +1 pt on Figure-ish acc |
| Sessions | 8 manual sessions + 3 automated overnight runs |
| Score trajectory | 6891 → 6950 → 6963 → 6979 → 7014 → 7020 → 7040 → **7060** |

---

## What Worked

1. **Reducing steering EMA alpha (alphaOffset -0.085 → -0.10, effective alpha 0.35 → 0.25)** — +19 pts.
   Counter-intuitively improved BOTH accuracy AND smoothness simultaneously. Less smoothing on steering
   eliminated noise-driven corrections that were hurting path accuracy.

2. **More responsive throttle (throttleAlpha 0.30 → 0.60)** — +40 pts. Faster speed adaptation on
   curves allowed better path tracking without steering changes. Synergistic with steering smoothing.

3. **Per-track CFG architecture** (+16 pts for the architecture alone, then +80 pts of subsequent
   per-track tuning). Allowed each track to run at its true optimum instead of a compromised global value.

4. **isLoop8 classifier (Figure-ish bowtie detection)** — fixed a false loop detection that had permanently
   disabled the terminal stop logic, recovering the 400-pt completion bonus.

5. **Collision detection bug fix** — corrected silent false KEEPs that had been inflating scores.
   Overnight 2.0 re-ran 150 experiments cleanly and confirmed the real optimum.

6. **EMA before rate limiter** (architecture rule) — ensured the rate limiter capped pre-smoothed signals,
   not raw noisy commands. Reversal caused a Grand Prix collision.

---

## What Didn't Work

1. **Obstacle bypass tightening** — every attempt to reduce safetyMargin, bypassMinScale, or
   maxLateralFromPath caused collisions. The obstacle geometry defines a physical minimum clearance.

2. **Curvature-adaptive lookahead** — kCurv=2.0 caused -141 pts. Pure pursuit geometry requires
   LONGER lookahead on curves (to maintain smooth arc), not shorter. Counter-intuitive.

3. **betaHeading changes in either direction** — 0.22 caused -136 pts (too much lag); 0.40 caused
   accuracy loss. 0.25-0.30 is the narrow sweet spot.

4. **turnRef below 1.1** — 0.9 killed S-Curve accuracy -69 pts. Earlier slowdown trigger is harmful.

5. **lookaheadScale changes on Figure-ish** — any ±0.05 deviation from 1.0 caused -55 to -85 acc.
   Completely frozen.

6. **Early stop on loop tracks** — stopping after 1 lap without full path completion loses the
   400-pt completion bonus. Incompatible with scoring model.

---

## If I Did This Again

1. **Fix the collision detector first**, before running any experiments. The silent failure cost ~7
   false KEEPs and the full re-run of 150 experiments in Overnight 2.0.

2. **Profile which parameters interact before running sweeps** — several parameters were tried in
   isolation that only show gains in combination (betaHeading + throttleAlpha, kH + kPH).

3. **Per-track architecture from the start** — the universal CFG approach hit a ceiling at 6963.
   The per-track architecture added +97 pts but could have been built in Session 1.

4. **Verify the DOM score formula on day 1** — the `.result-score` cap at 2000 and the 5th `.rr-val`
   for collisions were both bugs that required careful discovery. Write a score validator first.
