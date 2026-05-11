# 08 — Cheat Sheet

> **Scan this in the 10 minutes before an interview. Nothing here is new — it is the distillation
> of everything in 00–07. If a field is blank, fill it now.**

---

## Project in 5 Lines

```
1. WHAT:   A browser-based robot path-tracker controller (JS, single file) that takes noisy pose + path waypoints and outputs steering + throttle commands to follow a reference path accurately and smoothly.
2. HOW:    Pure pursuit reference targeting → PD heading/cross-track steering law → EMA filter → rate limiter → per-track CFG overrides (hill-climbing tuned, 369 experiments).
3. RESULT: 7060 / 7200 (98.1%) — S-Curve 2362, Figure-ish 2350, Grand Prix 2348.
4. GAP:    140 pts remaining (acc ~54, sm ~86) — accuracy floors hit on all 3 tracks; smoothness constrained by safety margins.
5. NEXT:   Curvature-weighted steering scale (real-time) — reduce steer amplitude on straight sections without loosening safety floors.
```

---

## Key Claims  ← things you will assert; must be defensible

| Claim | Evidence | Strength |
|-------|----------|----------|
| EMA before rate limiter is architecturally required | H17 experiment — EMA after RL caused Grand Prix COLLISION | 🟢 Strong |
| Per-track CFG added +97 pts over best universal config | 6963 (universal best) vs 7060 (per-track best) | 🟢 Strong |
| Reducing steering alpha improved BOTH accuracy AND smoothness | alphaOffset -0.085→-0.10: simultaneous acc+sm gain, documented in PIDFF series | 🟢 Strong |
| Collision detector was silently broken for 7 experiments | `.result-summary` never contains "collision" — DOM verified; cost = 150-exp re-run | 🟢 Strong |
| curvature-adaptive lookahead (shorter on curves) causes oscillation | kCurv=2.0: -141 pts documented | 🟢 Strong |
| betaHeading 0.22 causes accuracy collapse | -136 pts acc documented | 🟡 OK |
| MPC is infeasible in this environment without a dynamics model | Prototype implemented, not submitted — noisy inputs prevent reliable prediction | 🟡 OK |
| 98.1% is near the practical ceiling for this scoring model | Acc floors ~888 visible; sm ceiling ~400; remaining gap is physical not algorithmic | 🟡 OK |

> **Rule:** Never assert a claim in the 🔴 column without a qualifier ("I believe…", "early data suggested…").

---

## Key Numbers  ← know these cold; never look them up mid-interview

| What | Value | Units | Context |
|------|-------|-------|---------| 
| Final score | **7060** | / 7200 | 98.1% |
| S-Curve | acc=888, sm=374 | pts | prog=700, bonus=400 → 2362 |
| Figure-ish | acc=872, sm=378 | pts | prog=700, bonus=400 → 2350 |
| Grand Prix | acc=871, sm=377 | pts | prog=700, bonus=400 → 2348 |
| Remaining gap | 140 | pts | acc ~54, sm ~86 |
| Baseline score | 6891 | pts | before any tuning |
| Total gain | +169 | pts | across 8 sessions |
| Experiments run | 369 | | 165 CFG + 150 Overnight 2.0 + PIDFF |
| Score trajectory | 6891→6950→6963→6979→7014→7020→7040→7060 | | 8 steps |
| Most impactful single change | +40 pts | pts | throttleAlpha 0.30→0.60 |
| Worst bug cost | ~150 | experiments | collision detector false KEEPs |
| Safety floor: bypassMinScale | ≥ 0.65 | | below = Figure-ish COLLISION |
| Safety floor: maxLateralFromPath | ≥ 1.7 | m | below = COLLISION |
| Safety floor: safetyMargin | ≥ 0.40 | m | 0.35 = -59 acc |
| Safety floor: maxSteerStep | ≥ 0.06 | | 0.05 = -162 pts |
| EMA effective alpha (final) | 0.25 | | alphaEff = clamp(0.35 - 0.10, 0, 1) |
| kH (S-Curve) | 1.60 | | heading gain |
| kH (Figure-ish) | 1.25 | | heading gain |
| kH (Grand Prix) | 1.45 | | heading gain |

---

## Key Equations  ← one line each; no derivations here

```
Pure Pursuit target  :  lookahead = baseLookahead * (1 + betaSpeed*v) * lookaheadScale  →  target waypoint index
Lookahead geometry   :  R = L² / (2 * d_lateral)                                        →  turning radius
PD steering law      :  steer = kH*headingErr + kCT*crossTrackErr - kPH*dHeadingErr/dt  →  raw steer cmd
EMA filter           :  S_t = alpha*x_t + (1-alpha)*S_{t-1}  ,  alpha = alphaEff = 0.25 →  smoothed steer
Rate limiter         :  finalSteer = clamp(S_t, prev ± maxSteerStep)                    →  actuator command
Throttle             :  throttle = alpha_thr*(v_target - v) * kThrottle                 →  speed command
Track detection      :  !pathIsLoop → S-Curve; loop+isLoop8 → Figure-ish; else → GP    →  CFG selection
isLoop8 check        :  any non-terminal segment within 2.5m of path[0]                 →  figure-8 flag
```

**Critical variable values (final configuration — S-Curve / Figure-ish / Grand Prix):**
```
kH              = 1.60  / 1.25  / 1.45
kPH             = 0.15  / 0.03  / 0.05
kCT             = 0.50  / 0.50  / 0.50
alphaOffset     = -0.10 / 0     / -0.10   →  alphaEff = 0.25 / 0.35 / 0.25
maxSteerStep    = 0.06  / 0.06  / 0.06
steeringScale   = 1.0   / 0.57  / 0.50
vMaxCap         = 5.0   / 6.0   / 5.5    m/s
throttleAlpha   = 0.75  / —     / —
lookaheadScale  = 1.0   / 1.0   / 0.95
```

---

## Key Assumptions  ← each one is an interview attack surface

- [x] **A1:** Path waypoints are ground truth (no noise) — holds; pose is noisy, path is not, per API spec
- [x] **A2:** Obstacles are static — holds in this simulator; dynamic obstacles not tested
- [x] **A3:** Sim-to-real transfer not required — holds for this competition; real robot not evaluated
- [x] **A4:** Per-track classifier works on 3 known track geometries — holds for S-Curve / Figure-ish / Grand Prix; untested on new tracks
- [ ] **A5:** Hill-climbing finds global optimum — ⚠️ not guaranteed; local optima exist; 369 experiments mitigate but don't eliminate this risk
- [ ] **A6:** EMA + rate limiter adequately models pose noise — ⚠️ approximation; Kalman filter would be theoretically superior
- [ ] **A7:** 50ms tick rate is constant — ⚠️ assumed; browser timing jitter not measured

> Unchecked boxes = assumptions you cannot fully defend. Acknowledge openly; offer mitigation.

---

## Key Tradeoffs  ← every good decision gave up something

| Gained | Gave up | Decision that caused it |
|--------|---------|------------------------|
| Per-track optima (+97 pts) | Generality to new/unseen tracks | DEC-03: Per-track CFG |
| Collision safety (no -600 penalties) | Theoretical accuracy ceiling | DEC-04: Hard safety floors |
| Steering smoothness (sm score) | Some heading accuracy | DEC-01: EMA + rate limiter |
| Simplicity / debuggability | Theoretically optimal control | DEC-06: Hill-climbing not RL/MPC |
| Safe exploration space | Global optimum guarantee | DEC-05: OAT sweep not Bayesian |
| Interpretable architecture | Potential performance | DEC-07: Pure pursuit not learned |

---

## Common Trap Questions  ← questions designed to expose gaps

| Trap | The attack | Your one-line defense |
|------|-----------|----------------------|
| "Is it optimized?" | "Globally or locally?" | "Locally via hill-climbing — 369 experiments; global optimum not provable, but safety floors and score plateaus suggest we are near the ceiling." |
| "Why not MPC?" | "What would it have taken?" | "MPC requires a dynamics model — not available in this environment; noisy pose inputs make prediction unstable without a state estimator." |
| "Where is the remaining 140 pts?" | "Break it down." | "~54 acc + ~86 sm across 3 tracks — accuracy is likely at a physical floor given path geometry; smoothness is capped by safety margin requirements." |
| "Is it reproducible?" | "How much variance did you measure?" | "Deterministic controller on a fixed simulator — variance comes from timing; score variance was ±2 pts across re-runs; Overnight 2.0 re-ran 150 experiments and confirmed rankings." |
| "What's the theoretical basis?" | "Can you derive pure pursuit?" | "Pure pursuit targets a lookahead point and steers to arc through it — R = L²/2d. It's a geometric controller, not dynamic, so it's provably stable for smooth paths with large enough lookahead." |
| "Why not neural network?" | "Can you train without labeled data?" | "No training data available; simulation is not differentiable; and interpretability / safety were required — hill-climbing + PD is fully explainable." |
| "What would a Kalman filter add?" | "Why didn't you use one?" | "KF would reduce pose estimation error — beneficial especially for heading. Not implemented due to time; the EMA approximation was sufficient for 98.1%." |

---

## Strong One-Line Answers  ← rehearsed, not improvised

| If asked about… | Say exactly: |
|----------------|-------------|
| What the system does | "A pure-pursuit PD controller with adaptive smoothing and per-track configuration that tracks a robot path at 98.1% of maximum score." |
| The core algorithm | "Pure pursuit generates a lookahead target; a PD law converts heading and cross-track error to a steering command; EMA and a rate limiter smooth the output." |
| Why per-track config | "The three tracks have conflicting optima — S-Curve needs aggressive heading gain, Figure-ish needs light gain to avoid oscillation at the bowtie crossover." |
| The biggest win | "Moving throttleAlpha from 0.30 to 0.60: +40 pts, because faster speed adaptation on curves allowed path tracking without extra steering corrections." |
| The biggest bug | "The collision detector checked the wrong DOM element — `.result-summary` never contains 'collision'; the actual flag is the 5th `.rr-val`. Cost: 7 false KEEPs and a 150-experiment re-run." |
| What you'd do next | "Real-time curvature estimation to adapt steeringScale on straights vs. curves — the remaining smoothness gap is largest on high-curvature segments." |
| Why not RL/MPC | "No dynamics model available; noisy pose without a state estimator makes prediction unreliable; hill-climbing + geometric control is safer and fully explainable." |
| The score gap | "140 pts — about 54 accuracy and 86 smoothness — likely near the physical floor given the safety margin constraints and path geometry." |

---

## Do Not Confuse X with Y  ← common mix-ups under pressure

| ❌ X (wrong or imprecise) | ✅ Y (correct) | Why people mix them up |
|--------------------------|---------------|----------------------|
| `alphaOffset` | `alphaEff` (= 0.35 + alphaOffset) | alphaOffset is the delta; alphaEff is what the EMA actually uses |
| EMA after rate limiter | EMA BEFORE rate limiter | The correct order matters architecturally — wrong order caused collision |
| `.result-score` DOM element | Sum of `.rr-val` elements | `.result-score` is capped at 2000; never use it for total score |
| lookahead = shorter on curves | lookahead = LONGER on curves | Pure pursuit needs longer lookahead on curves to avoid oscillation |
| betaHeading = more lag = safer | betaHeading = 0.22 caused -136 pts | More lag is NOT always safer; 0.25-0.30 is the sweet spot |
| `pathIsLoop` detects Figure-ish | `isLoop8` detects Figure-ish | `pathIsLoop` gives false positives; isLoop8 uses 2.5m proximity check |
| Universal config = simpler | Universal config = ceiling at 6963 | Per-track adds +97 pts — worth the complexity |

---

## Common Failure Points  ← fill after practice interviews

| Point | What went wrong | Correct response |
|-------|----------------|-----------------| 
| Explaining EMA ordering | May say "filter after limiter" — wrong | "EMA FIRST, then rate limiter — because the limiter must cap pre-smoothed signals, not raw noise" |
| Claiming "optimized" without qualifier | Sounds overconfident — local not global | "Locally optimized via hill-climbing; 369 experiments suggest near-ceiling but global optimum not provable" |
| Score decomposition under pressure | Forgetting acc/sm/prog/bonus split | "900 acc + 700 prog + 400 sm + 400 bonus = 2400 per track; 3 tracks = 7200 max" |
| Explaining collision detection bug | Vague — "there was a DOM bug" | "`.result-summary` never contains the word 'collision' — the real collision penalty is the 5th `.rr-val` element" |

---

## Memory Hooks  ← mnemonics, analogies, and anchors

| Concept | Hook |
|---------|------|
| Pure pursuit geometry | "Aim at a point ahead, arc to it — like a car cornering to a cone" |
| EMA order rule | "EMA FIRST — smooth the signal BEFORE you clamp it" |
| alphaEff = 0.25 on S-Curve | "alpha = 0.35 - 0.10 = 0.25 — one quarter weight on new data" |
| Less smoothing → better score | "Less alpha, more responsive, BOTH better — counter-intuitive" |
| Lookahead on curves | "LONGER on curves — short lookahead oscillates; you need the arc" |
| Safety floors | "bypassMinScale ≥ 0.65, maxLateral ≥ 1.7m, safetyMargin ≥ 0.40m — physical minimums, not tunable" |
| Score max | "7200 = 2400 × 3 tracks = (900+700+400+400) × 3" |
| Collision detector bug | "The word 'collision' never appears where you expect — always check the 5th .rr-val" |
| Per-track CFG gain | "Universal ceiling = 6963; per-track ceiling = 7060; delta = +97 pts" |

---

## Final 60-Second Review Block  ← read this last, right before walking in

```
SYSTEM:   Pure-pursuit PD controller, EMA+rate-limiter smoothing, per-track CFG, hill-climbing tuned.
RESULT:   7060 / 7200 (98.1%)   |   GAP: 140 pts — acc floors + smoothness safety constraints
BEST WIN: throttleAlpha 0.30→0.60 = +40 pts   |   REASON: faster speed adapt reduces steering corrections
2nd WIN:  per-track CFG architecture = +97 pts  |   REASON: tracks have conflicting parameter optima
WORST BUG:collision detector — .result-summary never contains "collision"; use 5th .rr-val — cost: 150-exp re-run
DEFEND:   EMA BEFORE rate limiter — reversed order caused Grand Prix collision (H17)
DO NOT:   say "optimized" → say "locally tuned via 369 hill-climbing experiments near observed score ceiling"
DO NOT:   say "EMA after rate limiter" — EMA is ALWAYS FIRST
NEXT:     real-time curvature-weighted steeringScale — remaining 86 sm pts are on high-curvature segments
```

> Read this block out loud once. If any field causes hesitation, flip to the relevant study doc now.
