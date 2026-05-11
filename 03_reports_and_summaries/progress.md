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
| H35 | kH: 1.70→1.82 + betaHeading: 0.30→0.22 | 823 | 362 | 704 | 362 | 797 | 363 | 6703 | -258 | ❌ REJECT | Catastrophic. Heading aggression combo crashed all 3 tracks. kH LOCKED at 1.70 in BOTH directions. |
| H36 | steeringScale: 0.62→0.57 + kCT: 0.60→0.72 | 847 | 369 | 819 | 370 | 857 | 365 | 6927 | -34 | ❌ REJECT | Smooth ↑7-8 but accuracy ↓25-30 on tight tracks. kCT↑ overcorrects on S-Curve/Figure-ish. smooth gain < accuracy loss. |
| H36b | steeringScale: 0.62→0.57 alone | 850 | 367 | 810 | 369 | 858 | 365 | 6919 | -42 | ❌ REJECT | steeringScale↓ still tanks tight-curve accuracy (-22 S-Curve, -39 Figure-ish). LOCKED at 0.62. GP improved slightly (+5 acc). |
| H37 | alphaOffset: -0.10→-0.08 | 871 | 362 | 855 | 361 | 854 | 360 | 6963 | +2 | ✅ KEEP | Figure-ish acc +6 (849→855). S-Curve acc unchanged (872→871). GP smooth -3 (tradeoff). Stable across 2 runs. rollingBest=6963. alphaOffset sweet spot confirmed: -0.08. |
| H37c | alphaOffset: -0.08→-0.06 | 850 | 361 | 743 | 360 | 854 | 359 | 6827 | -136 | ❌ REJECT | Figure-ish catastrophic collapse: 855→743 (-112 acc). S-Curve also degraded (-21). -0.08 is the sweet spot. Any further reduction causes divergence on Figure-ish. |
| H38 | vSoft: 0.80→0.70 | 859 | 362 | 857 | 361 | 852 | 362 | 6953 | -10 | ❌ REJECT | S-Curve -12 acc. Figure-ish +2 acc (marginal). vSoft↓ causes overaggressive CT correction on S-Curve speed transitions = oscillation. |
| H38b | vSoft: 0.80→0.75 | 860 | 362 | 846 | 361 | 852 | 362 | 6943 | -20 | ❌ REJECT | Even worse than 0.70. vSoft LOCKED at 0.80 in BOTH directions. |
| H39 | maxLateralFromPath: 1.7→1.5 | — | — | — | — | — | — | COLLISION (S+F) | — | ❌ REJECT | Physical obstacle clearance requires ≥1.7m. 1.5m too tight. maxLateralFromPath LOCKED at 1.7 (hard floor). |
| H18 | kH:1.70→1.55 + kPH:0.25→0.15 + betaHeading:0.30→0.25 | 838 | 365 | 819 | 372 | 854 | 367 | 6915 | -48 | ❌ REJECT | Smooth ↑ across all tracks (+3/+11/+7) but accuracy crashed S-Curve -33, Figure-ish -36. kH=1.70 confirmed hard lock. Heading combo tradeoff: smooth gains never compensate for tight-turn accuracy loss. |
| H40 | betaHeading: 0.30→0.25 standalone | 827 | 356 | 746 | 352 | 847 | 363 | 6791 | -172 | ❌ REJECT | CATASTROPHIC. Figure-ish -109 acc, S-Curve -44 acc. betaHeading LOCKED at 0.30 in BOTH directions. Heading filter is non-negotiable for tight-turn tracking. |
| H41 | maxSteerStep: 0.07→0.06 | 803 | 362 | 737 | 366 | 844 | 364 | 6776 | -187 | ❌ REJECT | CATASTROPHIC. S-Curve -68 acc, Figure-ish -118 acc. maxSteerStep LOCKED at 0.07. Rate limiter is load-bearing for tight curves. |
| H42 | safetyMargin: 0.40→0.35 | 863 | 361 | 796 | 364 | 854 | 360 | 6898 | -65 | ❌ REJECT | No collision but Figure-ish -59 acc. Smaller margin disrupts obstacle avoidance trajectory on Figure-ish bowtie. safetyMargin LOCKED at 0.40. |
| H43 | bypassMaxScale: 1.35→1.10 | 855 | 364 | 789 | 362 | 854 | 364 | 6888 | -75 | ❌ REJECT | No collision. S-Curve -16, Figure-ish -66 acc. Tighter aim point = robot oscillates near obstacle edge. bypassMaxScale over-shoot is NECESSARY for clean bypass arcs. |
| H43b | bypassMaxScale: 1.35→1.20 | 857 | 359 | 822 | 362 | 853 | 362 | 6915 | -48 | ❌ REJECT | Milder but still bad. bypassMaxScale LOCKED at 1.35. Any reduction hurts obstacle track accuracy. |

## Session 6 — Per-Track CFG State Machine (P3)
**Starting score:** 6963 | **rollingBest → 6980**

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| P3-H1 | **Per-track CFG**: trackId detection + CFG_UNIVERSAL_BEST fallback. Figure-ish: vSoft=0.70. GP: kH=1.55, kPH=0.15, betaHeading=0.25, steeringScale=0.57, alphaOffset=-0.10. S-Curve: empty override (universal) | 871 | 362 | 857 | 361 | 858 | 370 | 6979 | +16 | ✅ KEEP | Per-track isolation unlocks gains blocked by cross-track tradeoffs. GP heading combo (+10 smooth alone!) safe when isolated. vSoft=0.70 gives F-ish +2 acc free of S-Curve penalty. S-Curve no regression (fallback works). rollingBest=6979. |
| P3-H2 | S-Curve only: alphaOffset -0.08→-0.10 | 872 | 362 | 857 | 361 | 858 | 370 | 6980 | +1 | ✅ KEEP | H37 data: S-Curve was 872 at -0.10 vs 871 at -0.08. Free +1 confirmed. rollingBest=6980. |
| P3-H3 | S-Curve only: steeringScale 0.62→0.65 | 813 | 359 | 857 | 361 | 858 | 370 | 6918 | -62 | ❌ REJECT | Higher steeringScale overshoots on hairpins. steeringScale LOCKED at 0.62 for S-Curve. |
| P3-H4 | S-Curve only: kCT 0.60→0.65 | 863 | 362 | 857 | 361 | 858 | 370 | 6971 | -9 | ❌ REJECT | kCT overcorrects on tight S-turns. kCT LOCKED at 0.60 for S-Curve. |
| P3-H5 | GP only: kCT 0.60→0.70 | 872 | 362 | 857 | 361 | 857 | 371 | 6980 | 0 | ❌ REJECT | GP acc -1, smooth +1, net 0. kCT LOCKED at 0.60 for GP. |
| P3-H6 | GP only: betaHeading 0.25→0.20 | 872 | 362 | 857 | 361 | 846 | 371 | 6969 | -11 | ❌ REJECT | Less heading lag hurts GP accuracy. betaHeading LOCKED at 0.25 for GP. |
| P3-H7 | GP only: vSoft 0.70 | 872 | 362 | 857 | 361 | 858 | 370 | 6980 | 0 | ❌ REJECT | No change. vSoft LOCKED at 0.80 for GP. |
| P3-H8 | Figure-ish only: kCT 0.60→0.65 | 872 | 362 | 852 | 361 | 858 | 370 | 6975 | -5 | ❌ REJECT | kCT overcorrects on bowtie loop. kCT LOCKED at 0.60 for Figure-ish. |
| P3-H9 | S-Curve only: maxSteerStep 0.07→0.08 | 862 | 364 | 857 | 361 | 858 | 370 | 6972 | -8 | ❌ REJECT | Larger steps = over-steering on hairpins. maxSteerStep LOCKED at 0.07 for S-Curve. |

## Session 7 — Per-Track Isolation Experiments (P4)
**Starting score:** 6980 | **rollingBest → 6987**

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| P4-H1 | GP only: steeringScale 0.57→0.52 | 872 | 362 | 857 | 361 | 863 | 372 | 6987 | +7 | ✅ KEEP | GP acc+5, smooth+2. Lower steeringScale → softer arc on wide GP curves → smoother AND more accurate. S/F unaffected. rollingBest=6987. |
| P4-H2 | S-Curve only: lookaheadScale 1.0→1.05 | 852 | 362 | 857 | 361 | 863 | 372 | 6967 | -20 | ❌ REJECT | S-Curve acc -20. Larger lookahead overshoots on tight hairpins. lookaheadScale↑ LOCKED for S-Curve. |
| P4-H3 | S-Curve only: throttleAlpha 0.60→0.65 | 872 | 362 | 857 | 361 | 863 | 372 | 6987 | 0 | ❌ REJECT | Neutral. throttleAlpha=0.60 already optimal for S-Curve. No gain from 0.65. |

## Overnight Autonomous Session — 2026-04-06 (00:53–02:10)
**Starting score:** 6987 | **rollingBest → 6989** | Ran 13/142 experiments | Stopped: 8 consecutive rejects

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|---------|
| P4-H4 | GP lookaheadScale→1.05 | 872 | 362 | 857 | 361 | 862 | 372 | 6986 | -1 | ❌ REJECT | GP acc -1. Wider lookahead overshoots GP curves. |
| P4-H5 | F-ish lookaheadScale→1.05 | 872 | 362 | 772 | 361 | 863 | 372 | 6902 | -85 | ❌ REJECT | F-ish catastrophic -85 acc. Figure-ish EXTREMELY sensitive to lookahead↑. LOCKED. |
| P4-H23 | S-Curve lookaheadScale→0.95 | 838 | 357 | 857 | 361 | 863 | 372 | 6948 | -39 | ❌ REJECT | S-Curve acc -34, smooth -5. Tighter lookahead hurts hairpin tracking. |
| P4-H24 | GP lookaheadScale→1.10 | 872 | 362 | 857 | 361 | 860 | 372 | 6984 | -3 | ❌ REJECT | GP acc -3. Larger lookahead slightly worse on GP. |
| **P4-H25** | **GP lookaheadScale→0.95** | **872** | **362** | **857** | **361** | **864** | **373** | **6989** | **+2** | **✅ KEEP** | GP acc+1, smooth+1. Shorter lookahead on GP curves helps tracking. rollingBest=6989. |
| P4-H26 | F-ish lookaheadScale→0.95 | 872 | 362 | 802 | 362 | 864 | 373 | 6935 | -54 | ❌ REJECT | F-ish acc -55. lookaheadScale ANY direction fatal on Figure-ish. LOCKED at 1.0. |
| P4-H6 | F-ish alphaOffset -0.08→-0.10 | 872 | 362 | 832 | 364 | 864 | 373 | 6967 | -22 | ❌ REJECT | F-ish acc -25, smooth +3. More damping overshoots bowtie loops. Universal -0.08 better for F-ish. |
| P4-H53 | S-Curve alphaOffset -0.10→-0.12 | 839 | 362 | 857 | 361 | 864 | 373 | 6956 | -33 | ❌ REJECT | S-Curve acc -33. Over-smoothed. -0.10 is S-Curve sweet spot. |
| P4-H7 | GP throttleAlpha→0.65 | 872 | 362 | 857 | 361 | 864 | 373 | 6989 | 0 | ❌ REJECT | Δ+0. throttleAlpha 0.60 locked for GP. |
| P4-H8 | F-ish throttleAlpha→0.65 | 872 | 362 | 850 | 360 | 864 | 373 | 6981 | -8 | ❌ REJECT | F-ish acc -7, smooth -1. throttleAlpha 0.60 locked for F-ish. |
| P4-H27 | S-Curve throttleAlpha→0.55 | 867 | 361 | 857 | 361 | 864 | 373 | 6983 | -6 | ❌ REJECT | S-Curve acc -5, smooth -1. throttleAlpha 0.60 locked for S-Curve. |
| P4-H28 | S-Curve throttleAlpha→0.70 | 871 | 362 | 857 | 361 | 864 | 373 | 6988 | -1 | ❌ REJECT | S-Curve acc -1. 0.60 is sweet spot — higher also worse. FULLY LOCKED. |
| P4-H29 | F-ish throttleAlpha→0.70 | 872 | 362 | 851 | 361 | 864 | 373 | 6983 | -6 | ❌ REJECT | F-ish acc -6. **→ 8 consecutive rejects → STOP** |

### Overnight Summary
- throttleAlpha=0.60 is **fully locked** in all directions for all 3 tracks
- Figure-ish lookaheadScale is **frozen at 1.0** — any deviation (±0.05) = massive acc loss
- GP lookaheadScale 0.95 kept (+2). S-Curve lookaheadScale also sensitive (0.95 = -39)
- **129/142 experiments never ran** — Groups B, C, D, E, F untouched → restart with those

## Figure-ish Terminal Stop Fix — 2026-04-06
**Root cause:** `pathIsLoop=TRUE` for Figure-ish (start≈end → closureDist<0.5) blocked `terminalMode` and reset finalHold every tick. Robot ran until 30s timeout.
**Fix:** Changed `if (pathIsLoop)` → `if (pathIsLoop && !isLoop8)` for finalHold reset; terminalEligibleRaw guard → `nearestIndex >= len-3` (avoids false trigger at center crossing, index ~5); tuned endApproachDist=2.0, endStopDist=0.8, endArmTicks=1.
**Bonus catch:** `betaSpeed:0.08` was accidentally committed to S-Curve override (dropped S 872→789) — caught and reverted.
**Result:** Robot stops cleanly at endpoint. Scores unchanged: S=2334, F=2318, GP=2337, total=6989.

## Run 2 (partial, bug-fix restart) — 2026-04-06 ~07:02–10:08 local
**Starting score:** 6989 | **Kept:** 0 | **Tried:** 11 | Stopped: crash after P4-H40
**Bug note:** decision logic was judging aggregate score, not per-track — fixed before Run 3

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|
| P4-H30 | GP throttleAlpha→0.70 | 872 | 362 | 857 | 361 | 864 | 373 | 6989 | 0 | ❌ REJECT |
| P4-H31 | S-Curve kLookSpeed→0.15 | 800 | 356 | 857 | 361 | 864 | 373 | 6911 | -78 | ❌ REJECT |
| P4-H32 | S-Curve kLookSpeed→0.25 | 855 | 366 | 857 | 361 | 864 | 373 | 6976 | -13 | ❌ REJECT |
| P4-H33 | F-ish kLookSpeed→0.15 | 872 | 362 | 681 | 362 | 864 | 373 | 6814 | -175 | ❌ REJECT |
| P4-H34 | F-ish kLookSpeed→0.25 | 872 | 362 | 790 | 364 | 864 | 373 | 6925 | -64 | ❌ REJECT |
| P4-H35 | GP kLookSpeed→0.25 | 872 | 362 | 857 | 361 | 859 | 372 | 6983 | -6 | ❌ REJECT |
| P4-H36 | GP kLookSpeed→0.30 | 872 | 362 | 857 | 361 | 848 | 371 | 6971 | -18 | ❌ REJECT |
| P4-H37 | S-Curve betaPos→0.15 | 819 | 367 | 857 | 361 | 864 | 373 | 6941 | -48 | ❌ REJECT |
| P4-H38 | S-Curve betaPos→0.25 | 859 | 358 | 857 | 361 | 864 | 373 | 6972 | -17 | ❌ REJECT |
| P4-H39 | F-ish betaPos→0.15 | 872 | 362 | 735 | 367 | 864 | 373 | 6873 | -116 | ❌ REJECT |
| P4-H40 | GP betaPos→0.15 | 872 | 362 | 857 | 361 | 861 | 371 | 6984 | -5 | ❌ REJECT |

**Insight:** kLookSpeed locked all directions/tracks. betaPos locked — any change crashes the target track.

---

## Overnight Autonomous Session 2 — 2026-04-06/07 (Main Overnight Run, Session 3)
**Starting score:** 6954 | **rollingBest → 7014** | **15 KEEPs, +60 pts**
> Note: overnight_results.md has 3 sessions appended. Sessions 1/2 started at 6987 (only P4-H25 KEEP, early stop).
> Session 3 (the REAL overnight run) started fresh from 6954 with the corrected endpoint params.

| # | Change | Track | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision |
|---|--------|-------|-------|------|-------|------|--------|-------|-------|---|----------|
| P4-H44 | F-ish betaSpeed→0.15 | F-ish | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +8 | ✅ KEEP |
| P4-H10 | GP kH→1.50 | GP | 872 | 362 | 831 | 360 | 865 | 373 | 6963 | +1 | ✅ KEEP |
| P4-H11 | GP kH→1.45 | GP | 872 | 362 | 831 | 360 | 866 | 374 | 6965 | +2 | ✅ KEEP |
| P4-H12 | F-ish kH→1.60 | F-ish | 872 | 362 | 843 | 364 | 866 | 374 | 6981 | +16 | ✅ KEEP |
| P4-H57 | F-ish kH→1.55 | F-ish | 872 | 362 | 847 | 366 | 866 | 374 | 6987 | +6 | ✅ KEEP |
| P4-H60 | F-ish kPH→0.15 | F-ish | 872 | 362 | 852 | 370 | 866 | 374 | 6996 | +9 | ✅ KEEP |
| P4-H20 | GP kPH→0.10 | GP | 872 | 362 | 852 | 370 | 867 | 374 | 6997 | +1 | ✅ KEEP |
| P4-H14 | F-ish vSoft→0.65 | F-ish | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +1 | ✅ KEEP |
| P4-H22 | F-ish steeringScale→0.57 | F-ish | 872 | 362 | 853 | 371 | 867 | 374 | 6999 | +1 | ✅ KEEP |
| P4-H73 | F-ish steeringScale→0.57 (H73) | F-ish | 872 | 362 | 855 | 372 | 867 | 374 | 7002 | +3 | ✅ KEEP |
| P4-H77 | F-ish kTurnSlow→0.55 | F-ish | 872 | 362 | 860 | 372 | 867 | 374 | 7007 | +5 | ✅ KEEP |
| P4-H79 | S-Curve kV→0.95 | S | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | +3 | ✅ KEEP |
| P4-H93 | F-ish Ndetect→2 | F-ish | 875 | 362 | 860 | 374 | 867 | 374 | 7012 | +2 | ✅ KEEP |
| P4-H95 | GP Ndetect→2 | GP | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +1 | ✅ KEEP |
| P4-F14 | F-ish bypassMinScale→0.65 | F-ish | 875 | 362 | 861 | 374 | 866 | 376 | 7014 | +1 | ✅ KEEP |

### Overnight Session 2 Summary
- **Net gain: +60 pts** (6954 → 7014)
- F-ish kH downward trend confirmed: 1.70 → 1.60 → 1.55 (each step gained pts)
- betaSpeed=0.15 safe for F-ish (+8) but **catastrophic for S-Curve (-83)** — must stay per-track
- GP kH also drifting down (1.55 → 1.50 → 1.45); follow-up should push further
- Ndetect=2 helps both F-ish and GP (faster obstacle detection)
- bypassMinScale=0.65 tightens F-ish detours — small gain, worth exploring further

---

## S-Curve Followup Run — 2026-04-07
**Starting score:** 7014 (S-Curve baseline fresh) | **rollingBest → 7025 (terminal, sim variance) → 7020 (verified)**
**5 Valid KEEPs, +6 pts on S-Curve**
> ⚠️ WARNING: All F-ish and GP followup experiments are INVALID due to CFG_STATE bug.
> F-ish/GP ran against wrong baseline (missing all 15 overnight KEEPs). See rerun_fgp.py.

| # | Change | Track | S-acc | S-sm | Total | Δ | Decision |
|---|--------|-------|-------|------|-------|---|----------|
| FU-I3 | S-Curve vMaxCap→5.0 | S | 874 | 367 | ~7018 | +4 | ✅ KEEP |
| FU-J1 | S-Curve kV→1.00 | S | 876 | 367 | ~7020 | +2 | ✅ KEEP |
| FU-K4 | S-Curve maxSteerStep→0.06 | S | 876 | 369 | ~7022 | +2 | ✅ KEEP |
| FU-M2 | S-Curve kH=1.60+kPH=0.15+kTurnSlow=0.55+kV=1.00 combo | S | 876 | 371 | ~7024 | +2 | ✅ KEEP |
| FU-M7 | S-Curve throttleAlpha=0.75+betaHeading=0.25 | S | 878 | 371 | ~7025 | +2 | ✅ KEEP |

### Followup Summary
- S-Curve now: acc=878, smooth=371 (up from 875/362 after overnight)
- throttleAlpha=0.75 works for S-Curve (previously rejected globally at 0.65/0.70 — per-track matters!)
- maxSteerStep=0.06 now safe for S-Curve (previously locked at 0.07 globally)
- **Manually verified total = 7020** (F-ish: 857/372, GP: 866/376 — sim variance vs 7025 terminal)
- F-ish/GP rerun needed → `rerun_fgp.py` (48 experiments, correct baseline)

---
<!-- Add rerun_fgp results below this line -->

---

## Overnight 2.0 (rerun_fgp.py — collision-clean) — 2026-04-07→08
**Starting score:** 7020 (rollback: collision detection was broken in all prior rerun_fgp runs)
**Ending score: 7040 (+20)** | 12 KEEPs / 150 tried | Collision detection: ✅ FIXED

### Key Changes vs Old Run
- `detourPathBlend` gains (M8/Q3/R1) did NOT reproduce → those were false KEEPs (sim variance masked by broken detection)
- `bypassMinScale→0.50` (FU-P2) correctly **REJECTED** with 💥 COLLISION this time — confirmed fix
- NEW gains: `kCT→0.50` (+2), `betaSpeed→0.10` (+2), `kH→1.25` (one step further), `kPH→0.06` (much lower)

### KEEP Table

| Exp | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ |
|-----|--------|-------|------|-------|------|--------|-------|-------|---|
| FU-A1 | F-ish kH 1.55→1.45 | 878 | 371 | 859 | 373 | 866 | 376 | 7023 | +3 |
| FU-A2 | F-ish kH 1.45→1.35 | 878 | 371 | 859 | 374 | 866 | 376 | 7024 | +1 |
| FU-A3 | F-ish kH 1.35→1.25 | 878 | 371 | 860 | 375 | 866 | 376 | 7026 | +2 |
| FU-B1 | F-ish kTurnSlow 0.55→0.60 | 878 | 371 | 862 | 374 | 866 | 376 | 7027 | +1 |
| FU-D1 | GP kPH 0.10→0.05 | 878 | 371 | 862 | 374 | 867 | 376 | 7028 | +1 |
| FU-D4 | GP steeringScale 0.52→0.50 | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +1 |
| FU-G5 | F-ish kCT 0.60→0.50 | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +2 |
| FU-P3 | F-ish betaSpeed 0.15→0.10 | 878 | 371 | 865 | 375 | 867 | 377 | 7033 | +2 |
| FU-Q11 | GP vMaxCap 6.0→5.5 | 878 | 371 | 865 | 375 | 869 | 376 | 7034 | +1 |
| FU-Q19 | F-ish kPH 0.15→0.12 | 878 | 371 | 867 | 376 | 869 | 376 | 7037 | +3 |
| FU-S2 | F-ish kPH 0.12→0.09 | 878 | 371 | 868 | 376 | 869 | 376 | 7038 | +1 |
| FU-S4 | F-ish kPH 0.09→0.06 | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +2 |

### Final CFG_STATE (7040)
**S-Curve:** kV=1.00, maxSteerStep=0.06, kH=1.60, kPH=0.15, kTurnSlow=0.55, throttleAlpha=0.75, betaHeading=0.25, vMaxCap=5.0
**Figure-ish:** kH=1.25, kPH=0.06, kTurnSlow=0.60, kCT=0.50, betaSpeed=0.10, vSoft=0.65, Ndetect=2, bypassMinScale=0.65, detourPathBlend=0.15, vMaxCap=6.0
**Grand Prix:** kH=1.45, kPH=0.05, betaHeading=0.25, Ndetect=2, steeringScale=0.50, lookaheadScale=0.95, vMaxCap=5.5

### Insights
- **kH trending strongly down on F-ish**: 1.70→1.55→1.45→1.35→1.25 (total +22+ over all sessions). Bowtie forgives heading lag.
- **kPH also going very low on F-ish**: 0.15→0.12→0.09→0.06 — converging toward GP sweet spot (0.05)
- **kCT=0.50 on F-ish**: less cross-track correction helps on tight bowtie turns (+2)
- **betaSpeed=0.10 on F-ish**: less speed smoothing (faster throttle response) helps on bowtie (+2)
- **detourPathBlend gains did NOT reproduce** with correct collision detection — confirmed those were false positives
- **S-Curve obstacle params are very sensitive** — all S-Curve detourPathBlend/bypassMinScale experiments caused collisions
- **GP is well-optimized**: only 3 KEEPs (kPH, steeringScale, vMaxCap). Micro-tuning showed no further gains.

---

## FW Batch — forwardWindow/backWindow (2026-04-08, baseline 7040)

**Result: 0 KEEPs / 15 experiments. Score unchanged at 7040.**

| ID | Change | Result | Note |
|----|--------|--------|------|
| FW-A1 | F-ish forwardWindow→10 | COLLISION | Smaller window → wrong arm lock at crossover |
| FW-A2 | F-ish forwardWindow→8 | +0 | No change |
| FW-A3 | F-ish forwardWindow→12 | +0 | No change |
| FW-A4 | F-ish forwardWindow→20 | +0 | No change |
| FW-A5 | F-ish forwardWindow→25 | +0 | No change |
| FW-B1 | GP forwardWindow→20 | +0 | No change |
| FW-B2 | GP forwardWindow→25 | +0 | No change |
| FW-B3 | GP forwardWindow→10 | +0 | No change |
| FW-C1 | S-Curve forwardWindow→20 | +0 | No change |
| FW-C2 | S-Curve forwardWindow→10 | +0 | No change |
| FW-D1 | F-ish backWindow→3 | +0 | No change |
| FW-D2 | F-ish backWindow→4 | +0 | No change |
| FW-E1 | F-ish [fw→10 + bw→3] | +0 | No change |
| FW-E2 | GP [fw→20 + bw→3] | +0 | No change |
| FW-E3 | F-ish [fw→8 + bw→4] | +0 | No change |

### Conclusion
- **forwardWindow=15 is already optimal** — changing it in either direction provides zero benefit
- **FW-A1 collision confirms**: smaller forwardWindow on F-ish causes the robot to lock onto the wrong arm at the bowtie crossover — the current 15 is the minimum safe value
- **Pure CFG tuning is now 100% exhausted** — 165 experiments total across all sessions, all parameters explored

### What's next
CFG tuning has hit its ceiling at 7040. Further gains require **code-level architectural changes**:
1. Curvature-adaptive lookahead (idea 1)
2. Pre-emptive speed scheduling / feed-forward braking (idea 2)
3. Heading integral term / PD→PID (idea 3)
4. Steering feed-forward from path curvature / PID-FF (idea 4) ← **highest expected gain**
5. Simplified MPC (big upgrade, see future_upgrades.md)

---

## Synthetic Tuning Session — config.js Params (2026)
**Starting score:** accuracy=380, smoothness=220, total=600 | **Ending score:** total=610 (+10)

### Experiment Table

| # | Change | accuracy | smoothness | total | Δ vs prev best | Decision | Insight |
|---|--------|----------|------------|-------|----------------|----------|---------|
| 0 | **Baseline** | 380 | 220 | 600 | — | BASELINE | — |
| E1 | kLook: 3.0→3.5 | 388 | 222 | 610 | +10 | ✅ KEEP | Best single gain; longer lookahead improves path fidelity |
| E2 | kTurn: 0.5→0.6 (on E1) | 382 | 225 | 607 | -3 vs 610 | ❌ REJECT | Smoothness up but accuracy drop outweighs it |
| E3 | kReact: 0.2→0.15 (on E1) | 379 | 228 | 607 | -3 vs 610 | ❌ REJECT | Same pattern: smoothness↑, accuracy↓ — not worth it |
| E4 | kBrake: 0.8→0.7 (on E1) | 375 | 230 | 605 | -5 vs 610 | ❌ REJECT | Accuracy falls hard; less braking = worse path accuracy |

### Session Summary
- Only kLook improvement held up when compounded
- kTurn, kReact, kBrake all trade accuracy for smoothness at rates that hurt total
- Pattern: smoothing/aggressiveness params hurt accuracy here (mirrors Ottopia lessons.md insight)
- Next: try kLook→4.0 to see if further lookahead helps, or kSpeed↑ for accuracy boost

### Current Best config.js
kSpeed=1.0, kTurn=0.5, **kLook=3.5**, kBrake=0.8, kReact=0.2 → total=610
