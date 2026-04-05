# Ottopia Autoresearch — Program File

## Status
Phase: **Active tuning** — CFG plateau reached, pivoting to code-level changes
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
3. Change max 1-2 CFG parameters per experiment
4. Never touch API signatures (computeLookaheadPoint / computeControl)
5. safetyMargin must stay >= 0.30 at all times
6. Accept only if ALL 3-track aggregate improves (not single-track lucky run)
7. Progress must stay at 700, Completion bonus must stay at 400 (both MAXED)

## Score Decomposition
| Component  | Max  | Remaining gap | Notes |
|------------|------|---------------|-------|
| Accuracy   | 900  | ~136 pts      | Figure-ish worst (61 pts gap) |
| Progress   | 700  | **0 — MAXED** | Do not regress |
| Smoothness | 400  | ~114 pts      | Evenly distributed across tracks |
| Completion | +400 | **0 — MAXED** | Do not regress |

## Active Hypotheses (try in order)

### H18 — kPH reduction (less path-heading coupling oscillation)
> `kPH: 0.25 -> 0.15`
> Rationale: Lower kPH = less aggressive path-heading correction = less jerk = better smoothness.
> Risk: LOW-MED — may reduce accuracy if too aggressively low.
> Expected: Smoothness +10-20, Accuracy neutral or slight gain.

### H19 — vSoft reduction (more eCT gain at low speed)
> `vSoft: 0.8 -> 0.70`
> Rationale: Lower vSoft = cross-track correction activates harder at low speed = better curve accuracy.
> Risk: LOW — small bounded effect.
> Expected: Accuracy +5-15 on tight sections.

### H20 — betaSpeed slight increase
> `betaSpeed: 0.10 -> 0.15`
> Rationale: Slightly faster speed estimate -> throttle reacts quicker -> better curve handling.
> Risk: LOW — small change, already have throttleAlpha=0.60 working.
> Expected: Accuracy +5-10.

### H21 — steeringScale fine-tune
> `steeringScale: 0.62 -> 0.58`
> Rationale: H16 showed 0.55 was too low (noise), 0.58 is midpoint worth checking.
> Risk: LOW.
> Expected: Small smoothness gain if 0.62 is slightly over-aggressive.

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

## Completed Experiments
> See progress.md for the full log with component-level scores.

| # | Change | Total | Delta | Decision |
|---|--------|-------|-------|----------|
| 0 | Baseline | 6891 | — | BASELINE |
| H1-H17 | Various CFG + 1 code change | 6729-6950 | -162 to +59 | See progress.md |
| **H10** | throttleAlpha 0.30->0.60 + alphaOffset 0.085->-0.10 | **6950** | **+59** | BEST |

## Plateau Strategy
CFG tuning largely exhausted. Next lever is logic-level changes:
1. Curvature-aware lookahead (H22)
2. Speed-dependent steering EMA (H23)
3. Speed-dependent kCT (increase cross-track gain at low speeds)
