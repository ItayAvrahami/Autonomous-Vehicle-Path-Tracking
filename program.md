# Ottopia Autoresearch — Program File

## Status
Phase: **Active tuning** (near-plateau, S-rank on all 3 tracks)
Architecture: **LOCKED** — P1 + P2 + P3 structure, no API changes.

## Baseline (before autoresearch)
| Track       | Score | Max  | Gap  |
|-------------|-------|------|------|
| S-Curve     | 2296  | 2400 | 104  |
| Figure-ish  | 2290  | 2400 | 110  |
| Grand Prix  | 2305  | 2400 | 95   |
| **Total**   | **6891** | **7200** | **309** |

## Hard Constraints (NEVER violate)
1. Zero collisions — any collision = instant reject (-600 each)
2. No divergence flag — divergence = reject (x0.4 multiplier)
3. Change max 1-2 CFG parameters per experiment
4. Never touch API signatures (computeLookaheadPoint / computeControl)
5. safetyMargin must stay >= 0.30 at all times
6. Accept only if ALL 3-track aggregate improves (not single-track lucky run)

## Current CFG Baseline (locked reference)
```
kH: 1.70, kCT: 0.60, kPH: 0.25
lookaheadMin: 1.5, lookaheadMax: 4.5, kLookSpeed: 0.2
maxSteerStep: 0.07
betaPos: 0.2, betaHeading: 0.3, betaSpeed: 0.10
kTurnSlow: 0.5, turnRef: 1.1, vMin: 0.35
safetyMargin: 0.4, detourPathBlend: 0.15
forwardWindow: 15, backWindow: 2
```

## Score Decomposition (per official scoring)
| Component  | Max  | What penalises it | Current est. loss |
|------------|------|-------------------|-------------------|
| Accuracy   | 900  | Avg cross-track error — perfect line = max | ~50 pts/track |
| Progress   | 700  | Path coverage — must cover path fully | **0 — MAXED** (doing >1 lap on loop tracks) |
| Smoothness | 400  | Jerk = second derivative of steering | ~40 pts/track |
| Completion | +400 | Bonus for >97% path coverage (already achieved) | 0 — must not regress |

**Total remaining gap: ~309 pts across 3 tracks**
Priority order: Accuracy first → Smoothness → Progress (**MAXED — do not regress**)

## Active Hypotheses (try in order, one at a time)

### H1 — Smoothness: reduce steering jerk on S-curve
> `maxSteerStep: 0.07 → 0.05`
> Rationale: PRD §11 — "excess damping reducing progress" but we have progress headroom.
> Risk: LOW — slew cap reduction, bounded effect.
> Expected: Smoothness +10-20 on S-curve, negligible elsewhere.

### H2 — Accuracy: tighter path adherence on curves
> `kPH: 0.25 → 0.35`
> Rationale: §11 Config Guide — kPH improves path shape adherence especially on curves.
> Risk: LOW-MED — may interact with kH.
> Expected: Accuracy +10-20 on S-curve and Figure-ish.

### H3 — Smoothness + Accuracy balance
> `kH: 1.70 → 1.50` (reduce heading aggression slightly)
> Rationale: High kH = fast reaction but more jerk. At S-rank, jerk is the main remaining loss.
> Risk: MED — may reduce accuracy if too low.
> Expected: Smoothness +15, Accuracy ±5.

### H4 — Lookahead min tuning for tight turns
> `lookaheadMin: 1.5 → 2.0`
> Rationale: Slightly larger min reduces oscillation on S-curve entry/exit.
> Risk: LOW — bounded by lookaheadMax=4.5.
> Expected: Smoothness +5-10, Accuracy neutral.

### H5 — Heading filter smoothing
> `betaHeading: 0.3 → 0.25`
> Rationale: More smoothing = less heading jitter = better smoothness score.
> Risk: LOW-MED — more lag on sharp turns.
> Expected: Smoothness +10, Accuracy ±5.

### H6 — Combined H1+H2 (only after H1 and H2 proven individually)
> `maxSteerStep: 0.05 + kPH: 0.35`
> Only attempt after individual gains confirmed.

## Completed Experiments
| # | Change | S-Curve | Figure-ish | Grand Prix | Total | Delta | Decision |
|---|--------|---------|-----------|-----------|-------|-------|----------|
| 0 | Baseline | 2296 | 2290 | 2305 | 6891 | — | KEPT |

## Plateau Strategy (from PRD §13)
When params stop improving:
1. Add curvature-aware lookahead: `lookaheadEff = base / (1 + kCurv * |curvature|)`
2. Improve obstacle entry/rejoin shaping
3. Re-tune only small surrounding constants

## Notes
- Simulation takes ~20-40s per track for a well-functioning controller
- Wait for `.result-score` to stabilize before reading
- Reload page if browser state seems corrupted
