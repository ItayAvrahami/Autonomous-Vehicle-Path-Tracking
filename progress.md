# Ottopia Autoresearch — Experiment Log
> Append-only. Never delete rows. Add new experiments at the bottom.

## Session 1 — 2026-04-05
**Starting score:** 6891 | **Ending score:** 6950 (+59)

### Experiment Table

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| 0 | **Baseline** | 842 | 354 | 843 | 347 | 855 | 350 | 6891 | — | BASELINE | — |
| H1 | maxSteerStep: 0.07→0.05 | ? | ? | ? | ? | ? | ? | 6729 | -162 | ❌ REJECT | Rate limiter load-bearing; both acc+smooth crashed |
| H2 | betaHeading: 0.3→0.4 | ? | ? | ? | ? | ? | ? | 6859 | -32 | ❌ REJECT | Lag hurts accuracy. Smooth likely ↑ slightly — candidate for tradeoff combo |
| H3 | kCT: 0.60→0.70 | ? | ? | ? | ? | ? | ? | 6889 | -2 | ❌ REJECT | Noise — components unknown |
| H4 | throttleAlpha: 0.30→0.45 | ? | ? | ? | ? | ? | ? | 6900 | +9 | ✅ KEEP | Speed responsiveness helps accuracy |
| H5 | lookaheadMax: 4.5→6.0 | ? | ? | ? | ? | ? | ? | 6900 | 0 | ➖ NEUTRAL | Param not binding |
| H6 | alphaOffset: 0.085→-0.05 (on H4) | ? | ? | ? | ? | ? | ? | 6931 | +40 | ✅ KEEP | Steering smoothing helps both acc+smooth |
| H7 | alphaOffset: →-0.10 (on H4+H6) | ? | ? | ? | ? | ? | ? | 6940 | +49 | ✅ KEEP | More smoothing still good |
| H8 | alphaOffset: →-0.15 | ? | ? | ? | ? | ? | ? | 6898 | +7 | ❌ REJECT | Accuracy crashed — over-smoothed |
| H9 | alphaOffset: →-0.12 | ? | ? | ? | ? | ? | ? | 6907 | +16 | ❌ REJECT | Not better than H7 |
| H10 | throttleAlpha: 0.45→0.60 + alphaOffset -0.10 | 872 | 362 | 839 | 361 | 853 | 363 | **6950** | **+59** | ✅ **KEEP BEST** | Throttle+steering combo synergistic |
| H11 | throttleAlpha: →0.75 | ? | ? | ? | ? | ? | ? | 6944 | -6 | ❌ REJECT | Diminishing returns |
| H12 | betaPos: 0.2→0.30 | ? | ? | ? | ? | ? | ? | 6902 | -48 | ❌ REJECT | Noisy position estimate hurts all |
| H13 | kTurnSlow: 0.5→0.65 | ? | ? | ? | ? | ? | ? | 6907 | -43 | ❌ REJECT | Unknown component breakdown — retry in combo? |
| H14 | lookaheadMin: 1.5→1.2 | ? | ? | ? | ? | ? | ? | 6950 | 0 | ➖ NEUTRAL | Not binding |
| H15 | kH: 1.70→1.85 | ? | ? | ? | ? | ? | ? | 6892 | -58 | ❌ REJECT | Oscillation — acc crashed. Smooth unknown — maybe ↑? Tradeoff candidate with betaHeading |
| H16 | steeringScale: 0.62→0.55 | ? | ? | ? | ? | ? | ? | 6951 | +1 | ❌ REJECT | Noise only |
| H17 | code: 2nd EMA after rate-limiter | ? | ? | ? | ? | ? | ? | 6033 | -858 | 🚨 CRASH | Collision GP — too laggy after rate limiter |

### Session 1 Summary
- CFG tuning largely exhausted after 17 experiments
- Sweet spot found: `throttleAlpha=0.60`, `alphaOffset=-0.10` (steering EMA alpha = 0.25)
- Both lookahead bounds (min and max) confirmed non-binding
- Code-level changes (2nd EMA) are high risk — one caused collision
- Remaining gap: **~250 pts** (Accuracy: ~136, Smoothness: ~114)
- Figure-ish has largest accuracy gap (61 pts)

---
<!-- Add Session 2 experiments below this line -->

## Session 2 — 2026-04-05
**Starting score:** 6950 | **Ending score:** 6950 (no improvement)

### Experiment Table

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| H24 | kPH: 0.25→0.18 | 865 | 363 | 839 | 362 | 854 | 365 | 6948 | -2 | ❌ REJECT | Noise/slight regression. kPH reduction hurts S-Curve accuracy (-7). GP+F near neutral. kPH 0.25 is already optimal. |
| H25 | vSoft: 0.8→0.65 | 863 | 362 | 841 | 362 | 850 | 363 | 6941 | -9 | ❌ REJECT | vSoft lower hurts S-Curve (-9) and GP (-3), tiny gain on F (+3). More CT at low speed overshoots S-Curve tight turns. |
| H26 | kV: 0.9→0.75 | 858 | 363 | 832 | 361 | 854 | 362 | 6930 | -20 | ❌ REJECT | Lower kV = less speed P gain = accuracy drop on S+F. kV=0.9 is well-tuned. |
| H29 | turnRef: 1.1→0.9 | 808 | 363 | 835 | 360 | 853 | 362 | 6881 | -69 | ❌ REJECT | Earlier slowdown trigger devastates S-Curve accuracy (-64). Confirmed turnRef=1.1 is locked. |
| H30 | vMin: 0.35→0.25 | 872 | 362 | 839 | 361 | 853 | 363 | 6950 | 0 | ❌ REJECT | Exactly baseline — vMin not binding in any track. Add to non-binding params. |
| H32 | betaHeading: 0.3→0.22 | 818 | 357 | 777 | 363 | 835 | 364 | 6814 | -136 | ❌ REJECT | Massive accuracy crash all tracks. More heading smoothing = too much lag. betaHeading=0.3 is locked. |

### Session 2 Summary
- 6 consecutive rejects, no improvement found
- P1 OAT exhausted: kPH, vSoft, kV, turnRef, vMin, betaHeading all either locked or non-binding
- Key new insight: betaHeading must stay at 0.3 (both directions are bad: 0.4 hurts accuracy, 0.22 catastrophic)
- vMin confirmed non-binding
- turnRef=1.1 is locked (0.9 = -64 S-Curve accuracy)
- Remaining hope: P2 combos (H19 kCT+vSoft, H18 heading combo, H27 speed subsystem, H31 lookahead)

## Session 2 (continued) — P2 Combos
**Starting score:** 6950 | **Ending score:** 6950 (no improvement)

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| H19 | kCT: 0.60→0.70 + vSoft: 0.8→0.65 | 871 | 362 | 836 | 362 | 850 | 363 | 6944 | -6 | ❌ REJECT | Combo didn't synergize. More CT+lower vSoft creates oversteering oscillation not better tracking. |
| H27 | betaSpeed: 0.10→0.15 + kV: 0.9→1.05 | 829 | 365 | 833 | 361 | 851 | 363 | 6902 | -48 | ❌ REJECT | Faster speed estimate + higher kV too aggressive on S-Curve (-43 acc). Both locked. |
| H28 | kH: 1.70→1.60 + kPH: 0.25→0.18 | 841 | 363 | 842 | 365 | 857 | 366 | 6934 | -16 | ❌ REJECT | Clear tradeoff: F/GP +7 each (smooth+acc↑) but S-Curve -30 acc. kH/kPH critical for tight turns. |
| H31 | forwardWindow: 15→20 + kLookSpeed: 0.2→0.25 | 855 | 366 | 826 | 358 | 844 | 362 | 6911 | -39 | ❌ REJECT | Wider lookahead hurts all tracks — robot chases waypoints too far ahead. Both locked. |
| H34 | kCT: 0.60→0.75 + alphaOffset: -0.10→-0.13 | 860 | 363 | 832 | 363 | 849 | 366 | 6933 | -17 | ❌ REJECT | kCT consistently hurts even with more damping. GP smooth +3 but accuracy drops everywhere. |
| H22 | code: curvature-aware lookahead kCurv=2.0 | 804 | 359 | 778 | 361 | 844 | 363 | 6809 | -141 | ❌ REJECT | Shorter lookahead on curves = worse, not better. Robot can't plan ahead = jitter/oscillation. Architecture insight: pure pursuit benefits from LONGER not shorter lookahead on curves. |
| H23 | code: speed-dependent alphaOffset (+0.02 at v=0) | 855 | 358 | 840 | 361 | 852 | 362 | 6928 | -22 | ❌ REJECT | More responsive alpha at low speed hurts S-Curve accuracy (-17). Fixed alpha=0.25 remains optimal. |

## Session 3 — Obstacle Params + New Ideas
**Starting score:** 6950 | Baseline: throttleAlpha=0.60, alphaOffset=-0.10

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| H_OBS1 | safetyMargin:0.4→0.32 + corridorHalfWidth:1.2→0.90 + maxLateralFromPath:1.7→1.1 | — | — | — | — | — | — | COLLISION ALL 3 | — | ❌ REJECT | Hard constraint violated. maxLateralFromPath:1.1 too tight — obstacles require ≥1.5m lateral clearance. |
| H_OBS2 | detourForward:1.0→0.65 | 870 | 360 | 838 | 360 | 848 | 361 | 6937 | -13 | ❌ REJECT | Shorter detour arc = worse. Same lesson as H22: controller needs LONGER forward planning. 1.0 is sweet spot. |
| H_OBS3 | detourForward:1.0→1.5 | 837 | 361 | 841 | 362 | 853 | 365 | 6919 | -31 | ❌ REJECT | S-Curve acc tanked -35. S-Curve has different obstacle geometry than F/GP. 1.0 confirmed sweet spot. |
| H_OBS4 | rejoinTicks:20→30 | 872 | 362 | 836 | 362 | 852 | 363 | 6947 | -3 | ❌ REJECT | Non-positive within variance. 20 ticks adequate. |
| H_LAP1 | code: early stop when startDist<2.0 after 30% progress on loop tracks | 872 | 362 | 279 | 181 | 401 | 358 | CATASTROPHIC | -2151 | ❌ REJECT | Figure-8 path CROSSES itself at start point — startDist<2.0 triggers midway through loop (50% mark). GP stopped too early too. Wrong detection strategy. |
| H_LAP2 | code: early stop when nearestIndex>=len-2 on loop tracks | 872 | 362 | 511 | 280 | 717 | 365 | 5929 | -1021 | ❌ REJECT | Stopping at nearestIndex=len-2 (99% of segments) loses the 400-pt completion bonus. Scoring requires FULL path completion. Early stop strategy fundamentally incompatible with scoring system. |
| H_LAP3 | code: nearestIndex>=len-2 AND startDist<2.5 on ALL loop tracks | 872 | 362 | 849 | 362 | 393 | 365 | 6503 | -447 | ❌ REJECT | Figure-ish improved (+11) but Grand Prix catastrophic (-458). Stopping GP mid-run causes accuracy to tank (stationary robot penalized for remaining time). Need Figure-8-specific detection. |
| H_LAP4 | code: same as H_LAP3 but only for isLoop8=true paths (Figure-8 topology detection) | 872 | 362 | 839 | 361 | 853 | 363 | 6950 | 0 | ❌ REJECT | isLoop8 detection code was silently lost in file edits. No effect = baseline. |
| H_LAP5 | code: isLoop8 detection via segment-proximity scan (threshold 2.5m) + stop on Figure-8 paths only | 872 | 362 | 849 | 362 | 853 | 363 | 6961 | +11 | ✅ KEEP | Figure-ish acc +10 (839→849). Grand Prix fully preserved. isLoop8 correctly identifies Figure-ish (bowtie path has diagonal segment passing within 2.5m of start). Stopping after 1 full lap avoids repeated obstacle encounters on Figure-ish. rollingBest=6961. |
