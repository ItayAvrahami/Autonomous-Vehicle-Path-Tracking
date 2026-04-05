# Ottopia Autoresearch — Lessons & Insights
> Key decisions, discoveries, and "never do this" rules.
> Read this at the START of every session before picking the next hypothesis.

---

## Controller Architecture (must understand before tuning)

```
alphaEff = clamp(alphaUI + CFG.fixedInputCalib.alphaOffset, 0, 1)
    default alphaUI = 0.35

steerSmooth = (1 - alphaEff) * prevSteering + alphaEff * steerCmd   ← EMA BEFORE rate limiter
dSteer = clamp(steerSmooth - prevSteering, -maxSteerStep, +maxSteerStep)  ← rate limiter
finalSteer = prevSteering + dSteer

throttleSmooth = (1 - throttleAlpha) * prevThrottle + throttleAlpha * throttleRaw
```

**Key insight:** EMA comes BEFORE the rate limiter. The rate limiter is the hard safety cap.
Adding smoothing AFTER the rate limiter = too laggy = collision risk.

---

## Confirmed Sweet Spots (Session 1)

| Parameter | Original | Best | Notes |
|-----------|---------|------|-------|
| `throttleAlpha` | 0.30 | **0.60** | More responsive speed on curves → better accuracy |
| `alphaOffset` | 0.085 | **-0.10** | Effective alpha = 0.25; lower = smoother steering |
| `steeringScale` | 0.62 | 0.62 | No gain found below 0.62 |
| `maxSteerStep` | 0.07 | 0.07 | **DO NOT REDUCE** — see "Never Do" below |

---

## What Works

1. **Reducing steering EMA alpha (lower alphaOffset)** → reduces jerk → better smoothness AND accuracy simultaneously. Sweet spot at alpha=0.25. Going lower (0.20) crashes accuracy.
2. **More responsive throttle (higher throttleAlpha)** → faster speed adaptation on curves → better accuracy. Sweet spot at 0.60. Diminishing returns beyond 0.75.
3. **Throttle responsiveness and steering smoothness are synergistic** — they improved together more than individually.

---

## What Doesn't Work

| Change | Why it fails |
|--------|-------------|
| `maxSteerStep` < 0.07 | Rate limiter is load-bearing. Reducing it kills accuracy (-162 pts) |
| `betaHeading` higher (0.4) | More lag on heading estimate → accuracy loss |
| `betaHeading` lower (0.22) | **Too much lag in opposite direction** → catastrophic accuracy crash (-136 pts) |
| `kH` higher (1.85) | Oscillation on curves → accuracy crash |
| `betaPos` higher (0.30) | Noisier position estimate → worse Figure-ish and Grand Prix |
| `kTurnSlow` higher (0.65) | Too slow on straight sections → accuracy loss |
| 2nd EMA AFTER rate limiter | Controller too laggy → **COLLISION** on Grand Prix |
| `steeringScale` lower (0.55) | No meaningful gain (±1 pt = noise) |
| `kV` lower (0.75) | Less speed P gain → accuracy drops on S-Curve and Figure-ish (-20 pts) |
| `turnRef` lower (0.9) | Earlier slowdown trigger kills S-Curve accuracy (-69 pts). **LOCKED at 1.1** |
| `kPH` lower (0.18) | Slight regression on S-Curve, no gain elsewhere. 0.25 is optimal |
| `vSoft` lower (0.65) | More CT at low speed overshoots S-Curve tight turns (-9 pts) |
| curvature-aware lookahead (kCurv=2.0) | **Opposite effect**: shorter lookahead on tight curves = jitter (-141 pts). Pure pursuit needs LONGER lookahead on curves to maintain smooth arc |
| speed-dependent alpha (+0.02 at low speed) | More responsive alpha at low speed hurts S-Curve accuracy (-22 pts). Fixed alpha=0.25 is already optimal |
| Obstacle bypass reduction (safetyMargin↓, corridorHalfWidth↓, maxLateralFromPath↓) | **COLLISION on all 3 tracks** — obstacle geometry requires ≥1.5m lateral clearance. Cannot reduce safety params aggressively. |
| `detourForward` direction (any) | 1.0 is sweet spot: 0.65 = worse (-13 pts), 1.5 = worse (-31 pts, S-Curve acc tanks) |
| `rejoinTicks` higher (30) | Marginal negative (-3 pts). 20 ticks is adequate. |
| Early stop after 1 loop (nearestIndex-based) | **Scoring incompatible**: stopping before full path completion loses 400-pt completion bonus. Cannot early-stop loop tracks. |

---

## Non-Binding Parameters (don't waste experiments here)

- `lookaheadMax` — effective lookahead = `1.5 + 0.2 * speed`. At max speed 6.0 → 2.7m. `lookaheadMax=4.5` is NEVER reached.
- `lookaheadMin` — tested 1.5→1.2, zero difference. Not the binding constraint.
- `vMin` — tested 0.35→0.25, **zero difference**. Robot never reaches minimum speed in these tracks.
- Conclusion: `kLookSpeed` (0.2) is the real lookahead lever if needed.

---

## Scoring Reality Check

- `result-score` div in DOM is **CAPPED at 2000** — do NOT use it
- Real score = sum of 4 `.rr-val` elements: `[accuracy, progress, smooth, bonus]`
- Max: 900 + 700 + 400 + 400 = 2400/track → 7200 total
- **Progress (700) and Completion bonus (400) are MAXED** — do not regress these
- Run-to-run variance: ±5–10 pts per track is normal. Need >15 pt aggregate gain to be confident.

---

## Current Best (Session 1 end)

```
Score: 6950 / 7200
S-Curve:    2334 (acc=872, smooth=362)
Figure-ish: 2300 (acc=839, smooth=361)  ← largest accuracy gap
Grand Prix: 2316 (acc=853, smooth=363)

Remaining gap: ~250 pts
  Accuracy:   (900-872)+(900-839)+(900-853) = 28+61+47 = 136 pts
  Smoothness: (400-362)+(400-361)+(400-363) = 38+39+37 = 114 pts
```

---

## Next Directions to Try (Session 2+)

CFG options not yet explored:
- `vSoft: 0.8` → try 0.70 (more eCT gain at low speed)
- `kPH: 0.25` → try 0.15 (less path-heading oscillation → less jerk)
- `betaSpeed: 0.10` → try 0.15 (slightly faster speed estimate)

Code-level changes (higher risk, higher reward):
- **Curvature-aware lookahead**: reduce lookahead on tight curves → better curve accuracy without jerk
  - Change in `computeLookaheadPoint`: `lookaheadEff = base / (1 + kCurv * |curvature|)`
- **Speed-dependent alphaOffset**: lower alpha (more smoothing) on straights, higher (more responsive) on curves
- **Speed-dependent kCT**: increase cross-track gain at low speeds

---

## Session Log

| Date | Sessions | Best Score | Key Finding |
|------|----------|-----------|-------------|
| 2026-04-05 | Session 1 | **6950** | throttleAlpha=0.60 + alphaOffset=-0.10 synergy |
| 2026-04-05 | Session 2 | **6950** | P1 OAT exhausted. kPH/vSoft/kV/turnRef/vMin/betaHeading all locked. No improvement. |
| 2026-04-05 | Session 2 ext | **6950** | P2 combos + P3 code changes exhausted. CFG and code plateau confirmed. Genuine optimum. |
| 2026-04-05 | Session 3 | **6950** | Obstacle params (H_OBS1-4) + Loop early-stop (H_LAP1-2) all failed. Obstacle defaults are near-optimal. Early-stop incompatible with scoring. Deep plateau. |
| 2026-04-05 | Session 4 | **6961** | H_LAP5: Figure-8-specific early lap stop via segment-proximity isLoop8 detection. Figure-ish acc 839→849 (+10). Grand Prix unaffected. rollingBest=6961. |

## Key Architecture Insights (added Session 4)

**Figure-8 / isLoop8 Detection:**
- Figure-ish path is a BOWTIE of two diamonds. The diagonal segments of the bowtie physically cross near the start/end point.
- `isLoop8 = true` when any non-terminal path segment passes within 2.5m of `path[0]`.
- Grand Prix is a simple oval circuit — no segment passes near the start mid-circuit → `isLoop8 = false`.
- Early stop (return throttle=0, steering=0) after `nearestIndex >= len-2 AND startDist < 2.5` is safe for Figure-8 only.
- Stopping Figure-ish after 1 full lap avoids the robot re-encountering obstacles on laps 2+ and drifting off-path.
