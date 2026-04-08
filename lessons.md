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
| `lookaheadScale` on Figure-ish | ANY change from 1.0 is catastrophic: +0.05→-85 acc, -0.05→-55 acc. **FROZEN at 1.0** |
| `throttleAlpha` (any track) | 0.60 is globally locked. 0.55/0.65/0.70 all rejected per-track. No direction gains. |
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

## Current Best (Overnight 2.0, Collision-Clean — 2026-04-08)

```
Score: 7040 / 7200
S-Curve:    2349 (acc=878, smooth=371)   — unchanged from S-Curve followup
Figure-ish: 2346 (acc=869, smooth=377)  — Overnight 2.0: kH→1.25, kPH→0.06, kCT→0.50, betaSpeed→0.10, kTurnSlow→0.60
Grand Prix: 2345 (acc=869, smooth=376)  — Overnight 2.0: kPH→0.05, steeringScale→0.50, vMaxCap→5.5

Remaining gap: 160 pts
  Accuracy:   (900-878)+(900-869)+(900-869) = 22+31+31 = 84 pts
  Smoothness: (400-371)+(400-377)+(400-376) = 29+23+24 = 76 pts
```

> ⚠️ COLLISION DETECTION WAS BROKEN in all runs before Overnight 2.0.
> The first rerun_fgp session's KEEPs (detourPathBlend/bypassMinScale/lookaheadScale/vMaxCap gains)
> were re-validated in Overnight 2.0. Only 12 of 150 reproduced cleanly.

**Fallback guarantee:** `CFG_TRACK_OVERRIDES[unknown] || {}` → `CFG_UNIVERSAL_BEST` (6963 baseline).
Any undetected or unseen track runs on the best universal controller.

## Per-Track CFG Architecture (Sessions 6–8, Overnight + Followup + Overnight 2.0)

```
trackId:  0 = S-Curve     (!pathIsLoop)
          1 = Figure-ish  (pathIsLoop && isLoop8)
          2 = Grand Prix  (pathIsLoop && !isLoop8)
         -1 = undetected  → fallback to CFG_UNIVERSAL_BEST

CFG_UNIVERSAL_BEST = deep snapshot of base CFG at definition time (6963 score)
CFG_TRACK_OVERRIDES[trackId] merged on top via applyTrackCFG() at start of each exported function
fixedInputCalib nested object handled separately (deep merge)
```

**Active overrides — 7040 FINAL (Overnight 2.0, collision-clean, 2026-04-08):**

Track 0 (S-Curve) — unchanged:
```
fixedInputCalib: { alphaOffset: -0.10, vMaxCap: 5.0 }
kV: 1.00, maxSteerStep: 0.06, kH: 1.60, kPH: 0.15
kTurnSlow: 0.55, throttleAlpha: 0.75, betaHeading: 0.25
```

Track 1 (Figure-ish) — 7040 final:
```
fixedInputCalib: { vMaxCap: 6.0 }
vSoft: 0.65, endApproachDist: 4.00, endStopDist: 1.50, endArmTicks: 2
betaSpeed: 0.10, kH: 1.25, kPH: 0.06, steeringScale: 0.57
kTurnSlow: 0.60, Ndetect: 2, bypassMinScale: 0.65, detourPathBlend: 0.15, kCT: 0.50
```

Track 2 (Grand Prix) — 7040 final:
```
kH: 1.45, kPH: 0.05, betaHeading: 0.25, Ndetect: 2
fixedInputCalib: { steeringScale: 0.50, alphaOffset: -0.10, lookaheadScale: 0.95, vMaxCap: 5.5 }
```

## Collision Detection Bug (CRITICAL — discovered and fixed 2026-04-08)

**What broke:** The script checked `txt.includes('collision')` where `txt = .result-summary` text.
That element ALWAYS says "Run finished after 30.0s | Reason: path completed" — never "collision".
The -600 hit is a **5th** `.rr-val` element (vals[4]) which was never read.
Python recomputed total as `acc+prog+smooth+bonus` — completely ignored the JS total (which includes -600).

**Effect:** Every collision during the first rerun_fgp run was silently accepted as a valid score.
False-positive KEEPs: detourPathBlend 0.25/0.35/0.40, bypassMinScale→0.50 (all confirmed bad in Overnight 2.0).

**Fix:**
```js
const pageText = document.body.innerText || '';
const collision = txt.includes('collision') || pageText.includes('COLLISION') || vals.length > 4;
```

**Lesson:** Always verify the score formula reads ALL DOM elements. The simulator can output N+1 values.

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
| 2026-04-05 | Session 5 | **6963** | H37: alphaOffset -0.10→-0.08 (+2). Figure-ish acc +6 (849→855). All other P1/P2 hypotheses exhausted. ALL params now locked. Genuine CFG optimum reached. |
| 2026-04-05 | Session 6 | **6979** | P3-H1: Per-track CFG state machine (+16). GP heading combo+steeringScale+alphaOffset isolated → +10 smooth +4 acc. Figure-ish vSoft=0.70 isolated → +2 acc. S-Curve on CFG_UNIVERSAL_BEST fallback = no regression. |
| 2026-04-06 | Session 7 | **6989** | Figure-ish terminalMode fixed (pathIsLoop false positive). Robot now stops cleanly at endpoint. betaSpeed:0.08 S-Curve trap found and reverted. Score unchanged at 6989. |
| 2026-04-06/07 | Overnight (Main) | **7014** | 15 KEEPs, +60 pts. F-ish kH/kPH/betaSpeed/vSoft/steeringScale/kTurnSlow/Ndetect/bypassMinScale; GP kH/kPH/Ndetect; S kV. |
| 2026-04-07 | S-Curve Followup | **7020** | 5 S-Curve KEEPs (+6). vMaxCap/kV/maxSteerStep/kH-combo/throttleAlpha-combo. Manually verified. F-ish/GP followup INVALID (CFG bug). |
| 2026-04-08 | **Overnight 2.0** | **7040** | **12 KEEPs, +20 pts. Collision detection fixed. F-ish: kH→1.25, kPH→0.06, kTurnSlow→0.60, kCT→0.50, betaSpeed→0.10. GP: kPH→0.05, steeringScale→0.50, vMaxCap→5.5.** |

## New Locked Params (Sessions 5–6–7–8, Overnight + Followup)
| Param | Value | Notes |
|-------|-------|-------|
| alphaOffset | **-0.10** | Per-track locked. S-Curve and GP both use -0.10 override. |
| betaHeading | 0.30 global, **0.25 S+GP** | LOCKED globally. S-Curve 0.25 wins in combo (FU-M7). GP 0.25 kept. F-ish stays 0.30. |
| vSoft | 0.80 global, **0.65 F-ish** | LOCKED. 0.65 isolated to Figure-ish only (+1 acc). |
| maxSteerStep | **0.06 S**, 0.07 F/GP | S-Curve 0.06 keeps (+2). F-ish/GP 0.07 hard floor (0.06 untested F/GP). |
| safetyMargin | 0.40 | 0.35 hurts Figure-ish -59 acc. Hard floor. |
| maxLateralFromPath | 1.7 | 1.5 causes collision. Hard floor. |
| steeringScale | 0.62 global, **0.57 F-ish**, **0.52 GP** | LOCKED. Per-track. |
| kH | **1.60 S**, **1.55 F-ish**, **1.45 GP** | Downward trend. May go lower on F/GP (test in rerun_fgp). |
| throttleAlpha | 0.60 global, **0.75 S-Curve** | S-Curve 0.75 wins in combo (FU-M7). F-ish/GP 0.60 still locked. |
| Figure-ish lookaheadScale | 1.0 | **FROZEN.** Any change ±0.05 = catastrophic (-55 to -85 acc). |
| kLookSpeed | 0.20 | **LOCKED all 3 tracks, all directions** (Run 2: H31–H36 all rejected). |
| betaPos | 0.20 | **LOCKED all 3 tracks, all directions** (Run 2: H37–H40 all rejected). |
| betaSpeed (S-Curve) | **DO NOT SET** | 0.08 and 0.15 both gave -83 acc. Never apply globally or to S-Curve. |
| detourPathBlend (F-ish) | **0.15 — FROZEN** | 0.25/0.35/0.40/0.45 all REJECTED or COLLISION in Overnight 2.0. |
| bypassMinScale (F-ish) | **0.65 — HARD FLOOR** | 0.50 = COLLISION (confirmed with fixed detection). |
| lookaheadScale (F-ish) | **default — NO OVERRIDE** | P4(0.95) REJECTED in Overnight 2.0. |
| vMaxCap (F-ish) | **6.0 — NO OVERRIDE** | I5(5.0) REJECTED in Overnight 2.0. |
| S-Curve obstacle params | **ALL FROZEN** | Every detourPathBlend/bypassMinScale exp on S-Curve → COLLISION. |

## Key Architecture Insights (added Session 4)

**Figure-8 / isLoop8 Detection:**
- Figure-ish path is a BOWTIE of two diamonds. The diagonal segments of the bowtie physically cross near the start/end point.
- `isLoop8 = true` when any non-terminal path segment passes within 2.5m of `path[0]`.
- Grand Prix is a simple oval circuit — no segment passes near the start mid-circuit → `isLoop8 = false`.
- Early stop (return throttle=0, steering=0) after `nearestIndex >= len-2 AND startDist < 2.5` is safe for Figure-8 only.
- Stopping Figure-ish after 1 full lap avoids the robot re-encountering obstacles on laps 2+ and drifting off-path.

**Figure-ish terminalMode false-positive (fixed 2026-04-06):**
- Figure-ish start ≈ end (both in the LEFT cluster, ~0.5–1 unit apart) → `closureDist < loopClosureAbsDist(0.50)` → `pathIsLoop=TRUE` (false positive).
- `pathIsLoop=TRUE` caused two bugs:
  1. `terminalEligibleRaw = !pathIsLoop = FALSE` → terminalMode permanently disabled
  2. `if (pathIsLoop)` reset `finalHold.active=false` EVERY TICK → any terminalMode activation immediately cancelled
- **Fix:** `if (pathIsLoop && !isLoop8)` for the finalHold reset; `(!pathIsLoop || isLoop8)` for terminalEligibleRaw; guard changed to `nearestIndex >= len-3` to avoid false trigger at the center crossing (index ~5 out of 10).
- **Tuned endpoint params:** `endApproachDist=4.0, endStopDist=1.5, endArmTicks=2` → robot stops cleanly at endpoint. Score unchanged at 2318.
- **DO NOT use `endStopDist < 1.2`** — with `lookaheadMin=1.2`, the lookahead target always overshoots the endpoint by ≥1.2 units. `endStopDist: 0.8` never fires `nearEndCandidate`, so `terminalMode` never activates, robot arrives at endpoint at full speed, `nearestIndex` snaps to 0 before `lapDoneFlag` fires.
- **DO NOT use `nearestIndex > len * 0.5`** as guard — center crossing (index ~5) triggers it falsely.

**`betaSpeed` trap (discovered 2026-04-06):**
- `betaSpeed=0.08` on S-Curve dropped acc 872→789 (-83). Global default 0.10 is the sweet spot for S-Curve.
- `betaSpeed=0.08` was accidentally added to CFG_TRACK_OVERRIDES[0] — always check the override block when S-Curve regresses unexpectedly.
- Safe to try `betaSpeed` per-track in overnight runner (P4-H42/H43) now that the accidental commit is known.

| 2026-04-08 | **FW Batch** | **7040** | **forwardWindow/backWindow: 0 KEEPs / 15 experiments. CFG tuning 100% exhausted. Pure pursuit at ceiling. Next: code changes (PID-FF / MPC).** |
