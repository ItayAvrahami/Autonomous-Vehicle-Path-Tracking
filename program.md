# Ottopia Autoresearch — Program File

## Status
Phase: **Active tuning** — CFG plateau on OAT, moving to subsystem combos
Architecture: **LOCKED** — P1 + P2 + P3 structure, no API changes.

> **Before picking a hypothesis:** Read `lessons.md` for what's already been tried.
> **After each experiment:** Append result to `progress.md`.

## Current Best Baseline (Session 1 end)
| Track       | Score | Max  | Gap  |
|-------------|-------|------|------|
| S-Curve     | 2334  | 2400 | 66   |
| Figure-ish  | 2300  | 2400 | 100  |
| Grand Prix  | 2316  | 2400 | 84   |
| **Total**   | **6950** | **7200** | **250** |

Active CFG (what's committed):
```
throttleAlpha: 0.60       <- changed from 0.30
alphaOffset: -0.10        <- changed from 0.085 (effective steering alpha = 0.25)
```
Everything else at original defaults.

## Hard Constraints (NEVER violate)
1. Zero collisions — any collision = instant reject (-600 each)
2. No divergence flag — divergence = reject (x0.4 multiplier)
3. Change max 1-5 CFG parameters per experiment (combos must be same subsystem)
4. Never touch API signatures (computeLookaheadPoint / computeControl)
5. safetyMargin must stay >= 0.30 at all times
6. Accept only if ALL 3-track aggregate improves (not single-track lucky run)
7. Progress must stay at 700, Completion bonus must stay at 400 (both MAXED)

## Settled Parameters (do not retry)
| Param | Value | Verdict |
|-------|-------|---------|
| throttleAlpha | 0.60 | KEPT |
| alphaOffset | -0.10 | KEPT |
| maxSteerStep | 0.07 | LOCKED — rate limiter is load-bearing |
| steeringScale | 0.62 | LOCKED — sweet spot confirmed |
| kH | 1.70 | tested solo: oscillation when higher |
| betaPos | 0.20 | tested solo: worse when higher |
| betaHeading | 0.30 | tested solo: worse when higher |
| kCT | 0.60 | tested solo: noise only |
| kTurnSlow | 0.50 | tested solo: worse when higher |
| lookaheadMin/Max | 1.5/4.5 | NOT BINDING — kLookSpeed is the real lever |

## Score Decomposition
| Component  | Max  | Remaining gap | Notes |
|------------|------|---------------|-------|
| Accuracy   | 900  | ~136 pts      | Figure-ish worst (61 pts gap) |
| Progress   | 700  | **0 — MAXED** | Do not regress |
| Smoothness | 400  | ~114 pts      | Evenly distributed across tracks |
| Completion | +400 | **0 — MAXED** | Do not regress |

## Active Hypotheses (Session 2)
Strategy: subsystem-level combos — params in the same control loop tuned together.

### H18 — Heading oscillation system (Combo A)
> `kH: 1.70->1.55` + `kPH: 0.25->0.15` + `betaHeading: 0.3->0.25`
> Rationale: All 3 shape the same heading control loop. Individually each hurt or did nothing,
>   but rebalancing all 3 together reduces oscillation without sacrificing responsiveness.
> Risk: MED — test carefully. If accuracy drops on any track, revert all.
> Expected: Smoothness +20-40, Accuracy neutral or slight gain.

### H19 — Cross-track system (Combo B)
> `kCT: 0.60->0.70` + `vSoft: 0.8->0.65`
> Rationale: kCT alone was noise (-2 pts). vSoft lower = more CT correction at low speed on curves.
>   Together they amplify each other — more correction AND active at lower speeds.
> Risk: LOW-MED.
> Expected: Accuracy +15-30, especially Figure-ish (largest gap).

### H20 — Speed tracking system (Combo C)
> `betaSpeed: 0.10->0.15` + `kV: 0.9->1.1`
> Rationale: Faster speed estimate + stronger speed P gain = better throttle anticipation on curves.
>   Works on top of throttleAlpha=0.60 already in place.
> Risk: LOW.
> Expected: Accuracy +10-20.

### H21 — Lookahead dynamics (Combo D)
> `kLookSpeed: 0.2->0.28` + `forwardWindow: 15->20`
> Rationale: More speed-dependent lookahead + wider path search = better curve anticipation.
>   lookaheadMax is NOT binding so kLookSpeed is the real lever here.
> Risk: LOW-MED.
> Expected: Accuracy +10-20 on Grand Prix.

### H22 — Curvature-aware lookahead (CODE CHANGE)
> Modify computeLookaheadPoint: lookaheadEff = base / (1 + kCurv * |curvature|)
> Rationale: Reduce lookahead on tight curves -> less tracking lag -> better curve accuracy.
> Risk: MED — code change, test carefully on all 3 tracks.
> Expected: Accuracy +20-40, especially Figure-ish.

### H23 — Speed-dependent alphaOffset (CODE CHANGE)
> Lower steering EMA alpha on straights (smoother), higher on curves (more responsive).
> Rationale: Current fixed alpha=0.25 is a compromise. Dynamic could do better on both.
> Risk: MED-HIGH — interaction with rate limiter needs care.
> Expected: Smoothness +10-20, Accuracy +10-20.


### H24 — kPH solo OAT (P1 — try alone first before combo)
> `kPH: 0.25 -> 0.18`
> Rationale: Less path-heading coupling = less oscillation. Milder than H18 combo.
> Risk: LOW.

### H25 — vSoft solo OAT (P1)
> `vSoft: 0.8 -> 0.65`
> Same as H19 but standalone. Confirm it works alone before combining.

### H26 — kV reduction (P1)
> `kV: 0.9 -> 0.75`
> Rationale: Less aggressive speed P gain = smoother throttle = less jerk.
> Risk: LOW. Expected: Smoothness +5-15.

### H27 — betaSpeed + kV (P2 — speed subsystem)
> `betaSpeed: 0.10 -> 0.15` + `kV: 0.9 -> 1.05`
> Rationale: Faster speed estimate + slightly stronger gain = better throttle anticipation.
> Risk: LOW.

### H28 — kH reduction + kPH reduction (P2 — heading subsystem, softer version of H18)
> `kH: 1.70 -> 1.60` + `kPH: 0.25 -> 0.18`
> Rationale: Milder version of H18 — reduce heading aggression without going too far.
> Risk: LOW-MED.

### H29 — turnRef tuning (P1)
> `turnRef: 1.1 -> 0.9`
> Rationale: Lower turnRef = slow-down trigger activates earlier on curves = smoother entry.
> Risk: LOW. Expected: Accuracy +5-10 on S-Curve tight turns.

### H30 — vMin tuning (P1)
> `vMin: 0.35 -> 0.25`
> Rationale: Lower minimum speed = better position control at very tight sections.
> Risk: LOW.

### H31 — forwardWindow + kLookSpeed (P2 — lookahead subsystem)
> `forwardWindow: 15 -> 20` + `kLookSpeed: 0.2 -> 0.25`
> Rationale: Wider search + slightly more speed-adaptive lookahead = better curve anticipation.
> Risk: LOW-MED.

### H32 — betaHeading reduction (P1 — opposite direction from H2)
> `betaHeading: 0.3 -> 0.22`
> Rationale: H2 tried 0.4 (worse). Maybe 0.22 (MORE smoothing) helps reduce jerk.
> Risk: LOW. Expected: Smoothness +5-10.

### H33 — Full heading subsystem rebalance (P2 — all 3 heading params)
> `kH: 1.60 -> 1.55` + `kPH: 0.18 -> 0.15` + `betaHeading: 0.3 -> 0.22`
> Only try after H28 and H32 individually confirmed or near-neutral.
> Risk: MED.

### H34 — Tradeoff combo: kCT↑ + alphaOffset↓ (P2 — correction + damping)
> `kCT: 0.60->0.75` + `alphaOffset: -0.10->-0.13`
> Rationale: kCT↑ = stronger cross-track correction (accuracy↑, smooth↓).
>   alphaOffset↓ = more steering smoothing (smooth↑). Net: accuracy↑, smooth neutral.
> Based on: H3 showed kCT alone is noise (-2) — needs complementary smoothing.

### H35 — Tradeoff combo: kH↑ + betaHeading↓ (P2 — heading speed + noise filter)
> `kH: 1.70->1.82` + `betaHeading: 0.30->0.22`
> Rationale: kH↑ = faster heading correction (accuracy↑, smooth↓ = oscillation risk).
>   betaHeading↓ = more heading smoothing (smooth↑, damps oscillation).
> Based on: H15 showed kH alone caused oscillation. betaHeading↓ may cancel that.
> Risk: MED — monitor closely for oscillation.

### H36 — Tradeoff combo: steeringScale↓ + kCT↑ (P2 — softer steering + stronger correction)
> `steeringScale: 0.62->0.57` + `kCT: 0.60->0.72`
> Rationale: Lower scale = softer steering magnitude (smooth↑, acc↓).
>   Higher kCT = stronger cross-track correction (acc↑). Net: smooth↑, acc neutral.
> Based on: H16 showed steeringScale alone is noise. Combined with kCT may unlock both.

## Completed Experiments
> See progress.md for the full log with component-level scores.

| # | Change | Total | Delta | Decision |
|---|--------|-------|-------|----------|
| 0 | Baseline | 6891 | — | BASELINE |
| H1-H17 | Various OAT CFG + 1 code change | 6729-6950 | -162 to +59 | See progress.md |
| **H10** | throttleAlpha 0.30->0.60 + alphaOffset 0.085->-0.10 | **6950** | **+59** | BEST |

## Plateau Strategy
OAT exhausted. Using subsystem combos (H18-H21) then code-level changes (H22-H23).
Key insight: params in the same control loop must be rebalanced together, not one by one.


