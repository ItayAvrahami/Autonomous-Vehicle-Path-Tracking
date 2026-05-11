# 🚗 Autonomous Vehicle Path Tracking Controller with Agentic AI Tuning Loop

> **Engineering Deep Dive** — full story of problem, design decisions, controller evolution, agentic experimentation loop, and results.

![Score](https://img.shields.io/badge/Final%20Score-7060%20%2F%207200-brightgreen)
![Accuracy](https://img.shields.io/badge/Score%20Rate-98.1%25-blue)
![Experiments](https://img.shields.io/badge/Experiments%20Run-369-orange)

---

## 🏆 Result

| Metric | Value |
|--------|-------|
| **Final Score** | **7060 / 7200 (98.1%)** |
| Baseline (Day 1) | 6891 / 7200 |
| Total Gain | **+169 points** |
| Total Experiments | **369** |
| Sessions | 8 manual + 3 automated overnight runs |

### Score Progression

```
6891 ──► 6950 ──► 6963 ──► 6979 ──► 7014 ──► 7020 ──► 7040 ──► 7060
 Day 1    +59     +13     +16      +35      +6      +20      +20
 Start   (EMA   (PP+PD  (Per-   (Night-  (Night-  (Night-  (PIDFF
         tune)  tuned)  Track)    run1)    run2)    run3)   Final)
```

---

## 🧩 The Problem

The Ottopia challenge requires writing a **single JavaScript file** that runs as a robot controller inside a browser simulator. Every ~50 ms, the controller receives:

- **`path`** — reference waypoints `{x, y}` to follow (ground truth)
- **`pose`** — noisy `{x, y, heading, speed}` (true state not directly observable)
- **`obstacles`** — static obstacle positions `{x, y, r}`

And must output:
- **`steering`** — normalized `[-1, 1]`
- **`throttle`** — normalized `[-1, 1]`

### Scoring (per track × 3 tracks)

| Component | Max | Notes |
|-----------|-----|-------|
| Accuracy | 900 | Average distance from path centerline |
| Progress | 700 | Distance covered along path |
| Smoothness | 400 | Inverse of steering command variance |
| Completion bonus | 400 | Reaching the path endpoint |
| **Total** | **2400 × 3 = 7200** | |
| Collision penalty | −600 per hit | Hard floor — one hit = catastrophic |

**The real contest is accuracy vs. smoothness — both penalize each other.**

---

## 🚀 Engineering Journey

### Stage 1 — PD Controller (Baseline: 6891)

The first working controller used a **pure PD law on cross-track error (CTE)**:

```
steer = kP * crossTrackError + kD * d(crossTrackError)/dt
```

This is the classical starting point. It works on straight sections but has a critical flaw on curves: **it reacts only to lateral offset, not heading error**. On tight turns the robot overshoots, corrects back, and oscillates around the path.

*Lesson: CTE-only control is insufficient for curved path tracking.*

---

### Stage 2 — Pure Pursuit + PD Steering (6891 → 6963)

The upgrade was to replace the PD target with a **Pure Pursuit geometric reference**:

```
lookaheadDist = lookaheadMin + kLookSpeed * speed   // speed-adaptive
target = path point at lookaheadDist ahead of robot
headingError = angle_to_target - robot.heading
steer = kH * headingError + kCT * crossTrackError + kPH * d(headingError)/dt
```

**Why Pure Pursuit beats PD-on-CTE for curved paths:**

Pure pursuit selects a **lookahead target** ahead on the path, so the heading error it produces already encodes the curvature of the upcoming arc — the robot steers *toward* where the path is going, not just correcting where it already is. This eliminates most oscillation on curves.

> Three other controllers were evaluated:

| Controller | Verdict | Reason |
|------------|---------|--------|
| **Pure Pursuit + PD** ✅ | **Chosen** | Geometrically correct, no model needed, debuggable |
| MPC (Model Predictive Control) | Prototype only | Requires vehicle dynamics model — unavailable in browser sim. `agent_controller_mpc.js` was built but not submitted. |
| Stanley Controller | Rejected | Requires velocity normalization at low speed; less natural for fixed-timestep simulation |
| Pure PID on CTE | Baseline only | Oscillatory on curves; does not handle heading error |

*The MPC prototype exists in the repo. It was a deliberate evaluation — the decision to not submit it came from the inability to observe the vehicle's dynamics model (wheelbase, steering response latency) from the simulator API.*

---

### Stage 3 — EMA Signal Chain + Rate Limiter (→ 6979)

A critical architectural decision: **where the smoothing filter sits relative to the rate limiter**.

```
steerCmd  (raw from PD law)
    │
    ▼
steerSmooth = (1 - α) * prevSteering + α * steerCmd   ◄── EMA FIRST
    │
    ▼
dSteer = clamp(steerSmooth - prevSteering, -maxSteerStep, +maxSteerStep)  ◄── rate limiter SECOND
    │
    ▼
finalSteer = prevSteering + dSteer
```

Placing EMA *after* the rate limiter caused a Grand Prix collision. The rate limiter is a hard safety cap — it must see the pre-smoothed signal. Inverting this caused a -60 pt regression and a collision.

Similarly, a key insight was that **lower steering EMA alpha (0.35 → 0.25) improved BOTH accuracy AND smoothness simultaneously** — counter-intuitive but confirmed across 20 experiments. Less smoothing eliminated noise-driven micro-corrections that were actually hurting path accuracy.

---

### Stage 4 — Per-Track Configuration Architecture (→ 7014)

After Stage 3, tuning hit a wall at **6963**. The cause: **the 3 tracks have conflicting parameter optima**.

```
kH: S-Curve optimal = 1.70,  Figure-ish optimal = 1.25   ← impossible to reconcile in one value
kPH: S-Curve optimal = 0.25, Grand Prix optimal = 0.05
steeringScale: S-Curve = 0.62, Grand Prix = 0.50
```

The solution: a **per-track CFG architecture** with geometry-based track classification:

```javascript
// Track classifier from path geometry
pathMeta.isLoop = (dist(start, end) < 3.0);           // loop vs. open track
pathMeta.isLoop8 = isLoop && hasBowtieSignature(path); // Figure-8 (bowtie crossover)
// → switch to per-track CFG override block
```

Each track runs at its true parameter optimum. Universal config plateaued at 6963; per-track architecture added **+97 pts** from the architecture alone plus per-track tuning.

---

### Stage 5 — AI-Powered Autoresearch (→ 7060)

The final 97 points came from a **custom AI-assisted automated experimentation loop** — the `autoresearch-ottopia` skill.

#### How It Works

The system runs the full benchmark autonomously via **Playwright browser automation**, scores each run from the DOM, and iterates through parameter hypotheses:

```
┌─────────────────────────────────────────────────────┐
│                  AUTORESEARCH LOOP                   │
│                                                      │
│  1. Generate hypothesis (parameter + value + track)  │
│  2. Inject into controller JS via file write         │
│  3. Launch browser via Playwright                    │
│  4. Run all 3 tracks, scrape .rr-val score divs     │
│  5. Compare to best known score                     │
│  6. KEEP if gain > noise floor (15 pts), else REVERT │
│  7. Log result → append to experiment table         │
│  8. Repeat                                           │
└─────────────────────────────────────────────────────┘
```

#### Overnight Runs

| Run | Experiments | Key Discovery |
|-----|-------------|---------------|
| Overnight 1 | ~165 CFG sweep | Per-track kH/kCT/kPH optima confirmed |
| Overnight 2 | 150 re-run (collision fix) | Silent false KEEPs discovered — collision detector bug fixed |
| PIDFF series | 54 targeted | Final kPH=0.03 on Figure-ish → +20 pts |

#### Score from Autoresearch

```
Manual tuning ceiling:  6963
+ Per-track architecture: 7014
+ Overnight run 1:        7040
+ Overnight run 2+3:      7060  ← final submission
```

> The automated search found **parameter combinations that manual tuning could not** — specifically multi-parameter interactions like `(kH, kPH)` and `(throttleAlpha, alphaOffset)` that only show improvement together.

---

## 📊 What Was Tested

| Experiment | Peak | Verdict | Key Insight |
|------------|------|---------|-------------|
| Pure PD baseline | 6891 | Abandoned | CTE-only oscillates on curves |
| Pure Pursuit + PD | 6950 | ✅ Kept | Geometric correctness on curves |
| Curvature-adaptive lookahead (kCurv=2.0) | −141 pts | ❌ Abandoned | PP needs **longer** lookahead on curves — opposite of intuition |
| 2nd EMA after rate limiter | COLLISION | ❌ Abandoned | Controller too laggy → Grand Prix crash |
| Speed-dependent alphaOffset | −22 pts | ❌ Abandoned | Fixed α=0.25 already optimal |
| MPC prototype | Never scored | Prototype only | No dynamics model available |
| Universal config tuning | 6963 | Plateau hit | Conflicting per-track optima |
| Per-track CFG architecture | 7014 | ✅ Pivotal | +97 pts over universal config |
| Obstacle bypass tightening | COLLISION | ❌ Hard floor | Obstacle geometry defines physical minimum |
| betaHeading reduction (0.22) | −136 pts | ❌ Catastrophic | Heading estimate lag causes runaway |
| Early stop after 1 loop | −400 pts | ❌ Scoring incompatible | Loses completion bonus |
| Autoresearch overnight sweeps | 7060 | ✅ Final | Found multi-parameter optima unreachable by hand |

---

## 🚧 Obstacle Avoidance — 3-State FSM

A collision penalty of **−600 points** (per hit) is catastrophic — one hit destroys an entire track. Obstacle avoidance was therefore a hard constraint, not an optimization target.

The controller uses a **Finite State Machine** with three modes:

```
       ┌─────────────────────────────────────────────────────────┐
       │                      MODE: path                         │
       │   Normal Pure Pursuit + PD tracking                    │
       └─────────────────┬───────────────────────────────────────┘
                         │  obstacle detected in corridor
                         │  AND confirmed for Ndetect=3 ticks
                         ▼
       ┌─────────────────────────────────────────────────────────┐
       │                    MODE: detour                         │
       │  Compute adaptive bypass point:                        │
       │    offset = obstacle.r + safetyMargin (0.4m)           │
       │    side = whichever requires less lateral departure     │
       │    angle-scale offset by robot-obstacle geometry        │
       │  Blend detour point slightly toward path target        │
       │  (detourPathBlend=0.15) to avoid over-shooting          │
       └─────────────────┬───────────────────────────────────────┘
                         │  obstacle is behind robot
                         │  (longitudinal < −0.5m)
                         ▼
       ┌─────────────────────────────────────────────────────────┐
       │                    MODE: rejoin                         │
       │  Smoothly blend back to path target over rejoinTicks   │
       │  weight w = tick / rejoinTicks (0 → 1)                 │
       │  target = lerp(detourPoint, pathTarget, w)             │
       └─────────────────┬───────────────────────────────────────┘
                         │  cross-track error < rejoinCTThresh
                         │  AND path index advanced ≥ 2 waypoints
                         ▼
                    back to MODE: path
```

### Key Details

**Corridor detection** — an obstacle is considered "blocking" only if it lies within a forward-facing corridor of width `corridorHalfWidth=1.2m`. This prevents the robot from reacting to obstacles on the side of the track that it will never hit.

**Confirmation gate** — the obstacle must be detected for `Ndetect=3` consecutive ticks before the FSM commits to a detour. This prevents single noisy sensor readings from triggering unnecessary maneuvers.

**Automatic side selection** — the FSM picks the bypass side that requires the *smaller* lateral departure from the current path projection:
```javascript
state.detourSide = leftDeparture <= rightDeparture ? 1 : -1;
```

**Adaptive offset scaling** — the bypass offset is scaled by the angle between the robot heading and the robot-to-obstacle vector. Near-head-on encounters get a larger offset; glancing angles get a smaller one.

**Why safety floors were frozen** — every attempt to reduce `safetyMargin`, `bypassMinScale`, or `maxLateralFromPath` below their final values caused collisions on all 3 tracks. The obstacle geometry defines a **physical minimum clearance** that cannot be tuned away — this was confirmed by 5 separate experiment groups.

---

## 🏗 Final Architecture

```
INPUTS: path[], pose (noisy), obstacles[]
         │
         ▼
┌─────────────────────────┐
│  POSE FILTER (EMA)      │  β_pos=0.2, β_heading=0.3, β_speed=0.1
│  Reduces sensor noise   │  (per-parameter smoothing)
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  TRACK CLASSIFIER       │  isLoop, isLoop8 → select per-track CFG
│  (geometry heuristics)  │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐    ┌──────────────────────────┐
│  OBSTACLE FSM           │◄───│  MODE: path/detour/rejoin │
│  Corridor detection     │    └──────────────────────────┘
│  Bypass trajectory      │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  PURE PURSUIT           │  lookahead = min + kLookSpeed * speed
│  Speed-adaptive target  │  → headingError to lookahead point
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  PD STEERING LAW        │  steer = kH*eH + kCT*eCT + kPH*d(eH)/dt
│  Heading + Cross-Track  │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  EMA SMOOTHER (α=0.25)  │  MUST come before rate limiter
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│  RATE LIMITER           │  maxSteerStep=0.07 (DO NOT REDUCE)
└────────────┬────────────┘
             │
             ▼
       OUTPUT: steering, throttle
```

---

## 🔑 Key Engineering Decisions

### 1. Pure Pursuit over MPC
MPC was prototyped but not submitted. In a **time-constrained challenge with noisy inputs and no dynamics model**, a fully understood classical controller with known failure modes is more reliable than a theoretically superior one that cannot be safely debugged.

### 2. EMA before rate limiter (not after)
The rate limiter is a hard safety cap. It must receive the **pre-smoothed** signal. Reversing this caused a collision. This ordering is now an architectural constraint — never changed.

### 3. Per-track CFG over universal tuning
The 3 tracks have conflicting optima that are geometrically irreconcilable in a single parameter set. Per-track architecture unlocked +97 pts that were permanently locked behind the universal-config ceiling.

### 4. Hill-climbing over global optimization
Global optimizers (e.g. Bayesian, random sweep) would propose extreme parameter values that trigger −600 collision penalties. Hill-climbing with a conservative step-size keeps every candidate close to the last collision-safe config.

### 5. Fix the scoring bug before running experiments
The DOM `.result-score` div is **capped at 2000**, not 2400. Real score = sum of 4 `.rr-val` elements. A collision detector bug caused ~7 false KEEPs in Overnight 1, requiring a full 150-experiment re-run.

---

## 📁 Repository Structure

```
├── agent_controller_pidff.js       ← Final submitted controller
├── 01_outputs/                     ← Benchmark scores and run logs
│   └── run_pidff_results.md
├── 03_reports_and_summaries/
│   ├── lessons.md                  ← "Never do this" rules + sweet spots
│   └── progress.md                 ← Full experiment log (369 rows)
├── 04_scripts_and_code/            ← Playwright automation scripts
│   ├── run_pidff.py                ← Manual single-run scorer
│   ├── overnight_run.py            ← Automated overnight sweep
│   └── analyze_results.py          ← Score analysis utilities
├── 05_study_docs/
│   ├── 01_project_summary.md       ← Complete technical summary
│   ├── 04_design_decisions_and_alternatives.md  ← Every decision defended
│   └── 06_interview_study_guide.md
└── 08_figures_and_images/          ← Screenshots and simulation captures
```

---

## 🧠 What This Demonstrates

| Skill | Evidence |
|-------|----------|
| **Classical control theory** | PD → Pure Pursuit → per-track PD; understood why each upgrade was necessary |
| **MPC awareness** | Prototyped `agent_controller_mpc.js`; made an informed decision not to submit |
| **Signal processing** | EMA filter, rate limiter, ordering matters; empirically confirmed |
| **Automated experimentation** | 369 experiments via Playwright; overnight unattended runs |
| **AI-assisted engineering** | `autoresearch-ottopia` skill; LLM generates and evaluates hypotheses |
| **Debugging under uncertainty** | Discovered scoring DOM bug, collision detector bug; both required systematic investigation |
| **Engineering judgment** | Knew when to stop tuning (98.1% with 140 pts remaining — gap is smaller than cost of MPC) |

---

## 📸 Simulation Screenshots

| Track | Screenshot |
|-------|-----------|
| S-Curve | ![S-Curve](./08_figures_and_images/screenshot_sim_01.png) |
| Figure-ish | ![Figure-ish](./08_figures_and_images/screenshot_sim_02.png) |
| Grand Prix | ![Grand Prix](./08_figures_and_images/screenshot_sim_03.png) |

---

## 📖 Reading Path

1. **This README** — headline result and engineering story
2. [`agent_controller_pidff.js`](./agent_controller_pidff.js) — final controller (~350 lines, well-commented)
3. [`03_reports_and_summaries/lessons.md`](./03_reports_and_summaries/lessons.md) — what works, what breaks, and why
4. [`05_study_docs/04_design_decisions_and_alternatives.md`](./05_study_docs/04_design_decisions_and_alternatives.md) — every architectural decision with full tradeoff analysis
5. [`03_reports_and_summaries/progress.md`](./03_reports_and_summaries/progress.md) — full 369-experiment log

---

*Final controller: [`agent_controller_pidff.js`](./agent_controller_pidff.js) | Score: 7060 / 7200 | Experiments: 369*
