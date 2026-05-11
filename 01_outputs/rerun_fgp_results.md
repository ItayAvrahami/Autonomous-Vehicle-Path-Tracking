# F-ish + GP Re-Run Results
> Started: 2026-04-07T12:09:08.191690
> rollingBest at start: 7020
> Experiments: 49

| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |
|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|
| FU-A1 | F-ish kH →1.45 (continue downward trend; 1.70→1.55 gave +22) | 878 | 371 | 859 | 373 | 866 | 376 | 7023 | +3 | ✅ KEEP | Δ+3. no component change |
| FU-A2 | F-ish kH →1.35 (aggressive — bowtie forgives heading errors) | 878 | 371 | 859 | 374 | 866 | 376 | 7024 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-A3 | F-ish kH →1.25 (very aggressive — test lower bound) | 878 | 371 | 860 | 375 | 0 | 0 | 4684 | -2340 | ❌ REJECT(COLLISION) | Δ-2340. Figure-ish: acc+1 sm+1; Grand Prix: acc-866 sm-376 |
| FU-A6 | GP kH →1.40 (was -1 before; retry with better baseline) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4675 | ❌ REJECT(COLLISION) | Δ-4675. Figure-ish: acc-859 sm-374; Grand Prix: acc-866 sm-376 |
| FU-B1 | F-ish kTurnSlow 0.55→0.60 (earlier slowdown on bowtie) | 878 | 371 | 850 | 373 | 866 | 376 | 7014 | -10 | ❌ REJECT | Δ-10. Figure-ish: acc-9 sm-1 |
| FU-B2 | F-ish kTurnSlow →0.65 (push further if B1 kept) | 878 | 371 | 861 | 373 | 866 | 376 | 7025 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-B3 | GP kTurnSlow 0.50→0.55 (match F-ish winning param on GP) | 878 | 371 | 861 | 373 | 866 | 375 | 7024 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-B4 | GP kTurnSlow →0.60 (push further if B3 kept) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7025 | ❌ REJECT(COLLISION) | Δ-7025. S-Curve: acc-878 sm-371; Figure-ish: acc-861 sm-373; Grand Prix: acc-866 sm-376 |
| FU-D1 | GP kPH 0.10→0.05 (push further from kept 0.10) | 878 | 371 | 861 | 373 | 867 | 376 | 7026 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-D1 | GP kPH 0.10→0.05 (push further from kept 0.10) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4676 | ❌ REJECT(COLLISION) | Δ-4676. Figure-ish: acc-861 sm-373; Grand Prix: acc-866 sm-376 |
| FU-D2 | GP vSoft 0.80→0.70 (softer CT on GP wide curves) | 0 | 0 | 0 | 0 | 866 | 376 | 2342 | -4683 | ❌ REJECT(COLLISION) | Δ-4683. S-Curve: acc-878 sm-371; Figure-ish: acc-861 sm-373 |
| FU-B4 | GP kTurnSlow →0.60 (push further if B3 kept) | 878 | 371 | 861 | 373 | 867 | 376 | 7026 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-D1 | GP kPH 0.10→0.05 (push further from kept 0.10) | 878 | 371 | 861 | 373 | 867 | 376 | 7026 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-D2 | GP vSoft 0.80→0.70 (softer CT on GP wide curves) | 878 | 371 | 861 | 373 | 867 | 376 | 7026 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-D3 | GP kV 0.90→0.95 (match S-Curve kept param on GP long straights) | 878 | 371 | 861 | 373 | 867 | 375 | 7025 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-D4 | GP steeringScale 0.52→0.50 (slight further reduction on GP) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-D5 | GP betaSpeed 0.10→0.15 (match F-ish kept; faster speed on GP) | 878 | 371 | 861 | 373 | 867 | 376 | 7026 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-E3 | F-ish lookaheadMin 1.2→1.0 (tighter on bowtie crossings) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-E4 | GP lookaheadMin 1.2→1.5 (further lookahead on GP long straights) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-E5 | GP lookaheadMin 1.2→1.8 (even further on GP) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-F3 | GP lookaheadMax 4.5→5.5 (further reach on GP long straights) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-F4 | GP lookaheadMax 4.5→6.0 (very far on GP) | 878 | 371 | 0 | 0 | 867 | 377 | 4693 | -2334 | ❌ REJECT(COLLISION) | Δ-2334. Figure-ish: acc-861 sm-373 |
| FU-F5 | F-ish lookaheadMax 4.5→3.5 (tighter on bowtie) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-G4 | F-ish kCT 0.60→0.70 (more CT correction on bowtie) | 878 | 371 | 860 | 373 | 867 | 377 | 7026 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-G5 | F-ish kCT 0.60→0.50 (less CT on bowtie) | 878 | 371 | 861 | 372 | 867 | 377 | 7026 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc+0 sm-1 |
| FU-G6 | GP kCT 0.60→0.70 (more CT on GP — wide curves need precision) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-G7 | GP kCT 0.60→0.50 (less CT on GP) | 878 | 371 | 861 | 373 | 867 | 376 | 7026 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-H3 | F-ish throttleAlpha 0.60→0.70 (smoother speed on bowtie) | 878 | 371 | 859 | 373 | 867 | 377 | 7025 | -2 | ❌ REJECT | Δ-2. Figure-ish: acc-2 sm+0 |
| FU-H3b | F-ish throttleAlpha 0.60→0.75 (solo — matches S-Curve win value before testing combo) | 878 | 371 | 859 | 373 | 867 | 377 | 7025 | -2 | ❌ REJECT | Δ-2. Figure-ish: acc-2 sm+0 |
| FU-H4 | F-ish throttleAlpha 0.60→0.80 (very smooth on F-ish) | 878 | 371 | 859 | 373 | 867 | 377 | 7025 | -2 | ❌ REJECT | Δ-2. Figure-ish: acc-2 sm+0 |
| FU-H5 | GP throttleAlpha 0.60→0.70 (smoother speed on GP) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-H5b | GP throttleAlpha 0.60→0.75 (solo — matches S-Curve win value before testing combo) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-H6 | GP throttleAlpha 0.60→0.80 (very smooth on GP long straights) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-I5 | F-ish vMaxCap 6.0→5.0 (slower ceiling on bowtie — more control) | 878 | 371 | 864 | 372 | 867 | 377 | 7029 | +2 | ✅ KEEP | Δ+2. no component change |
| FU-J3 | GP kV 0.90→0.95 (match S-Curve win on GP) | 878 | 371 | 864 | 372 | 867 | 376 | 7028 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-K6 | GP maxSteerStep 0.07→0.06 (smoother steering on GP — matched S-Curve win FU-K4) | 878 | 371 | 864 | 372 | 863 | 378 | 7026 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-L2 | GP vMin 0.35→0.40 (faster minimum on GP — never slows too much) | 878 | 371 | 864 | 372 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-L3 | F-ish vMin 0.35→0.25 (slower minimum on bowtie crossing) | 878 | 371 | 864 | 372 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-M1 | F-ish combo: kH=1.45 + kTurnSlow=0.60 + kPH=0.10 | 878 | 371 | 864 | 372 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-M3 | GP combo: kH=1.40 + kV=0.95 + kTurnSlow=0.55 + kPH=0.05 | 878 | 371 | 864 | 372 | 866 | 377 | 7028 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-M4 | F-ish combo: lookaheadMin=1.0 + kH=1.45 + throttleAlpha=0.70 | 878 | 371 | 865 | 371 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. Figure-ish: acc+1 sm-1 |
| FU-M6 | GP combo: lookaheadMin=1.5 + vMaxCap=7.0 + throttleAlpha=0.70 | 878 | 371 | 864 | 372 | 854 | 372 | 7011 | -18 | ❌ REJECT | Δ-18. Grand Prix: acc-13 sm-5 |
| FU-M8 | F-ish obstacle: detourPathBlend 0.15→0.25 (tighter bypass on bowtie) | 878 | 371 | 865 | 372 | 867 | 377 | 7030 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-M9 | GP obstacle: detourPathBlend 0.15→0.25 (tighter bypass on GP) | 878 | 371 | 865 | 372 | 868 | 376 | 7030 | +0 | ❌ REJECT | Δ+0. Grand Prix: acc+1 sm-1 |
| FU-M11 | GP: vObsSafe 2.3→1.8 (slower during bypass on GP) | 878 | 371 | 865 | 372 | 864 | 376 | 7026 | -4 | ❌ REJECT | Δ-4. Grand Prix: acc-3 sm-1 |
| FU-N2 | GP throttleAlpha=0.75+betaHeading=0.25 (match S-Curve combo win) | 878 | 371 | 865 | 372 | 0 | 0 | 4686 | -2344 | ❌ REJECT(COLLISION) | Δ-2344. Grand Prix: acc-867 sm-377 |
| FU-O1 | GP kH 1.45→1.35 (continue F-ish trend on GP) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7030 | ❌ REJECT(COLLISION) | Δ-7030. S-Curve: acc-878 sm-371; Figure-ish: acc-865 sm-372; Grand Prix: acc-867 sm-377 |
| FU-O2 | GP kH 1.45→1.30 (aggressive — test GP lower bound) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7030 | ❌ REJECT(COLLISION) | Δ-7030. S-Curve: acc-878 sm-371; Figure-ish: acc-865 sm-372; Grand Prix: acc-867 sm-377 |
| FU-P1 | GP bypassMinScale→0.65 (copy F-ish overnight KEEP P4-F14 +1) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7030 | ❌ REJECT(COLLISION) | Δ-7030. S-Curve: acc-878 sm-371; Figure-ish: acc-865 sm-372; Grand Prix: acc-867 sm-377 |
| FU-P2 | F-ish bypassMinScale 0.65→0.50 (minimize detour = less off-track penalty) | 878 | 371 | 867 | 371 | 867 | 377 | 7031 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-P3 | F-ish betaSpeed 0.15→0.10 (less speed smoothing on bowtie — unexplored) | 878 | 371 | 865 | 373 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. Figure-ish: acc-2 sm+2 |
| FU-P4 | F-ish lookaheadScale→0.95 (copy GP overnight KEEP H25 to F-ish) | 878 | 371 | 866 | 373 | 867 | 377 | 7032 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-P5 | F-ish kPH 0.15→0.20 (push further from overnight KEEP P4-H60 +9acc) | 878 | 371 | 865 | 371 | 867 | 377 | 7029 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-1 sm-2 |

> **Session ended:** 2026-04-07T18:34:55.263189
> **Final rollingBest:** 7032 (gain +6 vs start 7026)
> **Kept:** 5  |  **Tried:** 49
> **S-Curve:**    acc=878 sm=371
> **Figure-ish:** acc=866 sm=373
> **Grand Prix:**  acc=867 sm=377
| FU-Q1 | F-ish vMaxCap 5.0→4.5 (push lower ceiling after +2 win) | 878 | 371 | 865 | 373 | 867 | 377 | 7031 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-Q2 | F-ish vMaxCap 5.0→4.0 (aggressive lower ceiling on bowtie) | 878 | 371 | 861 | 373 | 867 | 377 | 7027 | -5 | ❌ REJECT | Δ-5. Figure-ish: acc-5 sm+0 |
| FU-Q3 | F-ish detourPathBlend 0.25→0.35 (push tighter bypass after +1 win) | 878 | 371 | 870 | 372 | 867 | 377 | 7035 | +3 | ✅ KEEP | Δ+3. no component change |
| FU-Q4 | F-ish bypassMinScale 0.50→0.40 (push minimal detour further after +1 win) | 878 | 371 | 870 | 372 | 867 | 377 | 7035 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q5 | F-ish lookaheadScale 0.95→0.90 (push shorter horizon after +1 win) | 878 | 371 | 865 | 372 | 867 | 377 | 7030 | -5 | ❌ REJECT | Δ-5. Figure-ish: acc-5 sm+0 |
| FU-Q6 | F-ish steeringScale 0.57→0.55 (tighter steering — GP has 0.50, explore gap) | 878 | 371 | 870 | 372 | 867 | 377 | 7035 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q7 | F-ish kTurnSlow 0.65→0.70 (push earlier slowdown further after win) | 878 | 371 | 866 | 373 | 867 | 377 | 7032 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-4 sm+1 |
| FU-Q8 | F-ish kV→0.95 (match S-Curve win — unexplored on F-ish) | 878 | 371 | 868 | 372 | 867 | 377 | 7033 | -2 | ❌ REJECT | Δ-2. Figure-ish: acc-2 sm+0 |
| FU-Q9 | F-ish kH→1.30 (push below kept 1.35 — was collision at 1.25, try one step) | 878 | 371 | 868 | 373 | 867 | 377 | 7034 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-2 sm+1 |
| FU-Q10 | F-ish betaHeading→0.25 (match S-Curve win — not tried on F-ish solo) | 878 | 371 | 868 | 374 | 867 | 377 | 7035 | +0 | ❌ REJECT | Δ+0. Figure-ish: acc-2 sm+2 |
| FU-Q11 | GP vMaxCap 6.0→5.5 (apply F-ish vMaxCap strategy to GP long straights) | 878 | 371 | 870 | 372 | 869 | 376 | 7036 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-Q12 | GP vMaxCap 6.0→5.0 (aggressive — match F-ish winning value on GP) | 878 | 371 | 870 | 372 | 868 | 375 | 7034 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-Q13 | GP bypassMinScale→0.50 (copy F-ish P2 win — P1 tried 0.65 and rejected) | 878 | 371 | 870 | 372 | 869 | 376 | 7036 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q14 | GP detourPathBlend→0.25 (copy F-ish M8 win on GP) | 878 | 371 | 870 | 372 | 869 | 376 | 7036 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q15 | GP steeringScale 0.50→0.48 (push further after D4 +1 win) | 878 | 371 | 870 | 372 | 868 | 376 | 7035 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-Q16 | GP lookaheadScale 0.95→0.90 (push shorter horizon on GP) | 878 | 371 | 870 | 372 | 866 | 376 | 7033 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-3 sm+0 |
| FU-Q17 | GP kTurnSlow→0.60 (B4 was all-zeros bug — retry cleanly) | 878 | 371 | 870 | 372 | 867 | 375 | 7033 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-2 sm-1 |
| FU-Q18 | GP kH→1.40 (between current 1.45 and F-ish 1.35 — small step) | 878 | 371 | 870 | 372 | 868 | 376 | 7035 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-Q19 | F-ish kPH→0.12 (between current 0.15 and GP kept 0.05 — explore direction) | 878 | 371 | 870 | 373 | 869 | 376 | 7037 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-Q20 | GP kPH→0.03 (push below kept 0.05 — very low prop heading on GP) | 878 | 371 | 870 | 373 | 869 | 376 | 7037 | +0 | ❌ REJECT | Δ+0. no component change |

> **Session ended:** 2026-04-08T00:28:26.913470
> **Final rollingBest:** 7037 (gain +1 vs start 7036)
> **Kept:** 1  |  **Tried:** 69
> **S-Curve:**    acc=878 sm=371
> **Figure-ish:** acc=870 sm=373
> **Grand Prix:**  acc=869 sm=376
| FU-R1 | F-ish detourPathBlend 0.35→0.40 (small push after +3 win) | 878 | 371 | 868 | 375 | 869 | 376 | 7037 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-R2 | F-ish detourPathBlend 0.35→0.45 (medium push — less off-track during bypass) | 878 | 371 | 868 | 375 | 869 | 376 | 7037 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-A1 | F-ish kH →1.45 (continue downward trend; 1.70→1.55 gave +22) | 878 | 371 | 859 | 373 | 866 | 376 | 7023 | +3 | ✅ KEEP | Δ+3. no component change |
| FU-A2 | F-ish kH →1.35 (aggressive — bowtie forgives heading errors) | 878 | 371 | 859 | 374 | 866 | 376 | 7024 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-A3 | F-ish kH →1.25 (very aggressive — test lower bound) | 878 | 371 | 860 | 375 | 866 | 376 | 7026 | +2 | ✅ KEEP | Δ+2. no component change |
| FU-A6 | GP kH →1.40 (was -1 before; retry with better baseline) | 878 | 371 | 860 | 375 | 866 | 376 | 7026 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-B1 | F-ish kTurnSlow 0.55→0.60 (earlier slowdown on bowtie) | 878 | 371 | 862 | 374 | 866 | 376 | 7027 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-B2 | F-ish kTurnSlow →0.65 (push further if B1 kept) | 878 | 371 | 861 | 374 | 866 | 376 | 7026 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-B3 | GP kTurnSlow 0.50→0.55 (match F-ish winning param on GP) | 878 | 371 | 862 | 374 | 866 | 375 | 7026 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-B4 | GP kTurnSlow →0.60 (push further if B3 kept) | 878 | 371 | 862 | 374 | 866 | 375 | 7026 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-D1 | GP kPH 0.10→0.05 (push further from kept 0.10) | 878 | 371 | 862 | 374 | 867 | 376 | 7028 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-D2 | GP vSoft 0.80→0.70 (softer CT on GP wide curves) | 878 | 371 | 862 | 374 | 867 | 376 | 7028 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-D3 | GP kV 0.90→0.95 (match S-Curve kept param on GP long straights) | 878 | 371 | 862 | 374 | 867 | 375 | 7027 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-D4 | GP steeringScale 0.52→0.50 (slight further reduction on GP) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-D5 | GP betaSpeed 0.10→0.15 (match F-ish kept; faster speed on GP) | 878 | 371 | 862 | 374 | 867 | 376 | 7028 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-E3 | F-ish lookaheadMin 1.2→1.0 (tighter on bowtie crossings) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-E4 | GP lookaheadMin 1.2→1.5 (further lookahead on GP long straights) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-E5 | GP lookaheadMin 1.2→1.8 (even further on GP) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-F3 | GP lookaheadMax 4.5→5.5 (further reach on GP long straights) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-F4 | GP lookaheadMax 4.5→6.0 (very far on GP) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-F5 | F-ish lookaheadMax 4.5→3.5 (tighter on bowtie) | 878 | 371 | 862 | 374 | 867 | 377 | 7029 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-G4 | F-ish kCT 0.60→0.70 (more CT correction on bowtie) | 878 | 371 | 860 | 375 | 867 | 377 | 7028 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-2 sm+1 |
| FU-G5 | F-ish kCT 0.60→0.50 (less CT on bowtie) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +2 | ✅ KEEP | Δ+2. no component change |
| FU-G6 | GP kCT 0.60→0.70 (more CT on GP — wide curves need precision) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-G7 | GP kCT 0.60→0.50 (less CT on GP) | 878 | 371 | 864 | 374 | 867 | 376 | 7030 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-H3 | F-ish throttleAlpha 0.60→0.70 (smoother speed on bowtie) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-H3b | F-ish throttleAlpha 0.60→0.75 (solo — matches S-Curve win value before testing combo) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-H4 | F-ish throttleAlpha 0.60→0.80 (very smooth on F-ish) | 878 | 371 | 863 | 374 | 867 | 377 | 7030 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-H5 | GP throttleAlpha 0.60→0.70 (smoother speed on GP) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-H5b | GP throttleAlpha 0.60→0.75 (solo — matches S-Curve win value before testing combo) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-H6 | GP throttleAlpha 0.60→0.80 (very smooth on GP long straights) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-I5 | F-ish vMaxCap 6.0→5.0 (slower ceiling on bowtie — more control) | 878 | 371 | 865 | 373 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. Figure-ish: acc+1 sm-1 |
| FU-J3 | GP kV 0.90→0.95 (match S-Curve win on GP) | 878 | 371 | 864 | 374 | 867 | 376 | 7030 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-K6 | GP maxSteerStep 0.07→0.06 (smoother steering on GP — matched S-Curve win FU-K4) | 878 | 371 | 864 | 374 | 863 | 378 | 7028 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-L2 | GP vMin 0.35→0.40 (faster minimum on GP — never slows too much) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-L3 | F-ish vMin 0.35→0.25 (slower minimum on bowtie crossing) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-M1 | F-ish combo: kH=1.45 + kTurnSlow=0.60 + kPH=0.10 | 878 | 371 | 863 | 374 | 867 | 377 | 7030 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-M3 | GP combo: kH=1.40 + kV=0.95 + kTurnSlow=0.55 + kPH=0.05 | 878 | 371 | 864 | 374 | 866 | 377 | 7030 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-M4 | F-ish combo: lookaheadMin=1.0 + kH=1.45 + throttleAlpha=0.70 | 878 | 371 | 853 | 372 | 867 | 377 | 7018 | -13 | ❌ REJECT | Δ-13. Figure-ish: acc-11 sm-2 |
| FU-M6 | GP combo: lookaheadMin=1.5 + vMaxCap=7.0 + throttleAlpha=0.70 | 878 | 371 | 864 | 374 | 854 | 372 | 7013 | -18 | ❌ REJECT | Δ-18. Grand Prix: acc-13 sm-5 |
| FU-M8 | F-ish obstacle: detourPathBlend 0.15→0.25 (tighter bypass on bowtie) | 878 | 371 | 863 | 375 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. Figure-ish: acc-1 sm+1 |
| FU-M9 | GP obstacle: detourPathBlend 0.15→0.25 (tighter bypass on GP) | 878 | 371 | 864 | 374 | 868 | 376 | 7031 | +0 | ❌ REJECT | Δ+0. Grand Prix: acc+1 sm-1 |
| FU-M11 | GP: vObsSafe 2.3→1.8 (slower during bypass on GP) | 878 | 371 | 864 | 374 | 864 | 376 | 7027 | -4 | ❌ REJECT | Δ-4. Grand Prix: acc-3 sm-1 |
| FU-N2 | GP throttleAlpha=0.75+betaHeading=0.25 (match S-Curve combo win) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-O1 | GP kH 1.45→1.35 (continue F-ish trend on GP) | 878 | 371 | 864 | 374 | 863 | 378 | 7028 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-O2 | GP kH 1.45→1.30 (aggressive — test GP lower bound) | 878 | 371 | 864 | 374 | 861 | 379 | 7027 | -4 | ❌ REJECT | Δ-4. Grand Prix: acc-6 sm+2 |
| FU-P1 | GP bypassMinScale→0.65 (copy F-ish overnight KEEP P4-F14 +1) | 878 | 371 | 864 | 374 | 867 | 377 | 7031 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-P2 | F-ish bypassMinScale 0.65→0.50 (minimize detour = less off-track penalty) | 878 | 371 | 848 | 374 | 867 | 377 | 7015 | -16 | ❌ REJECT | Δ-16. Figure-ish: acc-16 sm+0 |
| FU-P3 | F-ish betaSpeed 0.15→0.10 (less speed smoothing on bowtie — unexplored) | 878 | 371 | 865 | 375 | 867 | 377 | 7033 | +2 | ✅ KEEP | Δ+2. no component change |
| FU-P4 | F-ish lookaheadScale→0.95 (copy GP overnight KEEP H25 to F-ish) | 878 | 371 | 861 | 375 | 867 | 377 | 7029 | -4 | ❌ REJECT | Δ-4. Figure-ish: acc-4 sm+0 |
| FU-P5 | F-ish kPH 0.15→0.20 (push further from overnight KEEP P4-H60 +9acc) | 878 | 371 | 862 | 373 | 867 | 377 | 7028 | -5 | ❌ REJECT | Δ-5. Figure-ish: acc-3 sm-2 |
| FU-Q1 | F-ish vMaxCap 5.0→4.5 (push lower ceiling after +2 win) | 878 | 371 | 863 | 373 | 867 | 377 | 7029 | -4 | ❌ REJECT | Δ-4. Figure-ish: acc-2 sm-2 |
| FU-Q2 | F-ish vMaxCap 5.0→4.0 (aggressive lower ceiling on bowtie) | 878 | 371 | 857 | 374 | 867 | 377 | 7024 | -9 | ❌ REJECT | Δ-9. Figure-ish: acc-8 sm-1 |
| FU-Q3 | F-ish detourPathBlend 0.25→0.35 (push tighter bypass after +1 win) | 878 | 371 | 864 | 375 | 867 | 377 | 6432 | -601 | ❌ REJECT(COLLISION) | Δ-601. Figure-ish: acc-1 sm+0 |
| FU-Q4 | F-ish bypassMinScale 0.50→0.40 (push minimal detour further after +1 win) | 878 | 371 | 863 | 374 | 867 | 377 | 7030 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-2 sm-1 |
| FU-Q5 | F-ish lookaheadScale 0.95→0.90 (push shorter horizon after +1 win) | 878 | 371 | 857 | 375 | 867 | 377 | 7025 | -8 | ❌ REJECT | Δ-8. Figure-ish: acc-8 sm+0 |
| FU-Q6 | F-ish steeringScale 0.57→0.55 (tighter steering — GP has 0.50, explore gap) | 878 | 371 | 865 | 375 | 867 | 377 | 7033 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q7 | F-ish kTurnSlow 0.65→0.70 (push earlier slowdown further after win) | 878 | 371 | 864 | 375 | 867 | 377 | 7032 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-Q8 | F-ish kV→0.95 (match S-Curve win — unexplored on F-ish) | 878 | 371 | 864 | 375 | 867 | 377 | 7032 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc-1 sm+0 |
| FU-Q9 | F-ish kH→1.30 (push below kept 1.35 — was collision at 1.25, try one step) | 878 | 371 | 865 | 374 | 867 | 377 | 7032 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc+0 sm-1 |
| FU-Q10 | F-ish betaHeading→0.25 (match S-Curve win — not tried on F-ish solo) | 878 | 371 | 862 | 375 | 867 | 377 | 7030 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-3 sm+0 |
| FU-Q11 | GP vMaxCap 6.0→5.5 (apply F-ish vMaxCap strategy to GP long straights) | 878 | 371 | 865 | 375 | 869 | 376 | 7034 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-Q12 | GP vMaxCap 6.0→5.0 (aggressive — match F-ish winning value on GP) | 878 | 371 | 865 | 375 | 868 | 375 | 7032 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-Q13 | GP bypassMinScale→0.50 (copy F-ish P2 win — P1 tried 0.65 and rejected) | 878 | 371 | 865 | 375 | 869 | 376 | 7034 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q14 | GP detourPathBlend→0.25 (copy F-ish M8 win on GP) | 878 | 371 | 865 | 375 | 869 | 376 | 7034 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-Q15 | GP steeringScale 0.50→0.48 (push further after D4 +1 win) | 878 | 371 | 865 | 375 | 868 | 376 | 7033 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-Q16 | GP lookaheadScale 0.95→0.90 (push shorter horizon on GP) | 878 | 371 | 865 | 375 | 866 | 376 | 7031 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-3 sm+0 |
| FU-Q17 | GP kTurnSlow→0.60 (B4 was all-zeros bug — retry cleanly) | 878 | 371 | 865 | 375 | 867 | 375 | 7031 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-2 sm-1 |
| FU-Q18 | GP kH→1.40 (between current 1.45 and F-ish 1.35 — small step) | 878 | 371 | 865 | 375 | 868 | 376 | 7033 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-Q19 | F-ish kPH→0.12 (between current 0.15 and GP kept 0.05 — explore direction) | 878 | 371 | 867 | 376 | 869 | 376 | 7037 | +3 | ✅ KEEP | Δ+3. no component change |
| FU-Q20 | GP kPH→0.03 (push below kept 0.05 — very low prop heading on GP) | 878 | 371 | 867 | 376 | 869 | 376 | 7037 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-R1 | F-ish detourPathBlend 0.35→0.40 (small push after +3 win) | 878 | 371 | 869 | 376 | 869 | 376 | 6439 | -598 | ❌ REJECT(COLLISION) | Δ-598. Figure-ish: acc+2 sm+0 |
| FU-R2 | F-ish detourPathBlend 0.35→0.45 (medium push — less off-track during bypass) | 878 | 371 | 870 | 376 | 869 | 376 | 6440 | -597 | ❌ REJECT(COLLISION) | Δ-597. Figure-ish: acc+3 sm+0 |
| FU-R3 | F-ish detourPathBlend 0.35→0.50 (aggressive — nearly on-track bypass) | 878 | 371 | 870 | 376 | 869 | 376 | 5840 | -1197 | ❌ REJECT(COLLISION) | Δ-1197. Figure-ish: acc+3 sm+0 |
| FU-R4 | F-ish detourPathBlend 0.35→0.55 (very aggressive bypass blend) | 878 | 371 | 868 | 376 | 869 | 376 | 5838 | -1199 | ❌ REJECT(COLLISION) | Δ-1199. Figure-ish: acc+1 sm+0 |
| FU-R5 | F-ish detourPathBlend 0.35→0.60 (upper bound test — where does blend stop helping?) | 878 | 371 | 866 | 376 | 869 | 376 | 5836 | -1201 | ❌ REJECT(COLLISION) | Δ-1201. Figure-ish: acc-1 sm+0 |
| FU-R6 | F-ish detourPathBlend 0.35→0.65 (aggressive upper limit — where does blend stop helping?) | 878 | 371 | 867 | 377 | 869 | 376 | 5838 | -1199 | ❌ REJECT(COLLISION) | Δ-1199. Figure-ish: acc+0 sm+1 |
| FU-R7 | F-ish detourPathBlend fine: 0.35→0.38 (micro between kept 0.35 and 0.40) | 878 | 371 | 868 | 376 | 869 | 376 | 6438 | -599 | ❌ REJECT(COLLISION) | Δ-599. Figure-ish: acc+1 sm+0 |
| FU-R8 | F-ish detourPathBlend fine: 0.35→0.42 (between 0.40 and 0.45 — narrow peak) | 878 | 371 | 870 | 376 | 869 | 376 | 6440 | -597 | ❌ REJECT(COLLISION) | Δ-597. Figure-ish: acc+3 sm+0 |
| FU-R9 | F-ish detourPathBlend fine: 0.35→0.48 (between 0.45 and 0.50 — narrow peak) | 878 | 371 | 870 | 376 | 869 | 376 | 6440 | -597 | ❌ REJECT(COLLISION) | Δ-597. Figure-ish: acc+3 sm+0 |
| FU-S1 | F-ish kPH 0.12→0.10 (next step lower — GP sweet spot is 0.05, test direction) | 878 | 371 | 867 | 376 | 869 | 376 | 7037 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-S2 | F-ish kPH 0.12→0.09 (fine-tune between 0.10 and 0.08) | 878 | 371 | 868 | 376 | 869 | 376 | 7038 | +1 | ✅ KEEP | Δ+1. no component change |
| FU-S3 | F-ish kPH 0.12→0.08 (push further toward GP direction) | 878 | 371 | 868 | 376 | 869 | 376 | 7038 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-S4 | F-ish kPH 0.12→0.06 (approach GP level — does F-ish tolerate very low kPH?) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +2 | ✅ KEEP | Δ+2. no component change |
| FU-S5 | F-ish kPH 0.12→0.05 (match GP sweet spot exactly — full convergence test) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-T1 | S-Curve detourPathBlend 0.15→0.20 (step 1 — test bypass blend on S-Curve obstacles) | 876 | 372 | 869 | 377 | 869 | 376 | 7039 | -1 | ❌ REJECT | Δ-1. S-Curve: acc-2 sm+1 |
| FU-T2 | S-Curve detourPathBlend 0.15→0.25 (step 2 — match first F-ish win value) | 876 | 371 | 869 | 377 | 869 | 376 | 6438 | -602 | ❌ REJECT(COLLISION) | Δ-602. S-Curve: acc-2 sm+0 |
| FU-T3 | S-Curve detourPathBlend 0.15→0.35 (step 3 — match F-ish current sweet spot) | 874 | 363 | 869 | 377 | 869 | 376 | 6428 | -612 | ❌ REJECT(COLLISION) | Δ-612. S-Curve: acc-4 sm-8 |
| FU-T4 | S-Curve detourPathBlend 0.15→0.45 (aggressive — test if S-Curve tolerates high blend) | 874 | 337 | 869 | 377 | 869 | 376 | 5802 | -1238 | ❌ REJECT(COLLISION) | Δ-1238. S-Curve: acc-4 sm-34 |
| FU-T5 | S-Curve bypassMinScale 0.75→0.65 (step 1 — match F-ish overnight KEEP P4-F14) | 877 | 369 | 869 | 377 | 869 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. S-Curve: acc-1 sm-2 |
| FU-T6 | S-Curve bypassMinScale 0.75→0.50 (step 2 — match F-ish current sweet spot) | 877 | 370 | 869 | 377 | 869 | 376 | 7038 | -2 | ❌ REJECT | Δ-2. S-Curve: acc-1 sm-1 |
| FU-T7 | S-Curve bypassMinScale 0.75→0.40 (aggressive — does S-Curve benefit from tighter aim?) | 877 | 371 | 869 | 377 | 869 | 376 | 7039 | -1 | ❌ REJECT | Δ-1. S-Curve: acc-1 sm+0 |
| FU-U1 | GP kH 1.45→1.44 (micro: between kept 1.45 and next test 1.43 — narrow the sweet spot) | 878 | 371 | 869 | 377 | 869 | 375 | 7039 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-U2 | GP kH 1.45→1.43 (micro: kept=1.45, rejected=1.40 — find exact peak) | 878 | 371 | 869 | 377 | 868 | 375 | 7038 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-U3 | GP steeringScale 0.50→0.49 (micro: kept=0.50, rejected=0.48 — narrow peak) | 878 | 371 | 869 | 377 | 868 | 375 | 7038 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-U4 | GP vMaxCap 5.5→5.4 (micro: kept=5.5, rejected=5.0 — find lower bound) | 878 | 371 | 869 | 377 | 868 | 375 | 7038 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-U5 | GP vMaxCap 5.5→5.3 (larger step — where does ceiling start to hurt accuracy?) | 878 | 371 | 869 | 377 | 866 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-3 sm+0 |
| FU-U6 | GP kPH 0.05→0.045 (micro between kept 0.05 and rejected 0.04) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-U7 | GP kPH 0.05→0.04 (retry solo cleanly — 0.03 was rejected, 0.04 never tried solo) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-U8 | GP betaSpeed 0.10→0.08 (BELOW default — unexplored direction, faster speed response) | 878 | 371 | 869 | 377 | 868 | 375 | 7038 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-U9 | GP betaSpeed 0.10→0.05 (aggressive below-default — test very fast speed response on GP) | 878 | 371 | 869 | 377 | 862 | 375 | 7032 | -8 | ❌ REJECT | Δ-8. Grand Prix: acc-7 sm-1 |
| FU-U10 | GP betaHeading 0.25→0.30 (above kept 0.25 — more heading smoothing on GP; untried direction) | 878 | 371 | 869 | 377 | 870 | 375 | 7040 | +0 | ❌ REJECT | Δ+0. Grand Prix: acc+1 sm-1 |
| FU-U11 | GP betaHeading 0.25→0.20 (below kept 0.25 — less smoothing, faster heading response) | 878 | 371 | 869 | 377 | 864 | 375 | 7034 | -6 | ❌ REJECT | Δ-6. Grand Prix: acc-5 sm-1 |
| FU-U12 | GP endApproachDist→4.0+endStopDist→1.5+endArmTicks→2 (apply F-ish endpoint fix — untested on GP) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-V1 | F-ish vSoft 0.65→0.60 (softer CT at low speed — smaller step from current 0.65) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-V2 | F-ish vSoft 0.65→0.55 (more aggressive — stronger CT threshold on bowtie) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-V3 | F-ish vSoft 0.65→0.70 (push higher — less CT at low speed; untried from correct baseline) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-V4 | F-ish kH 1.35→1.33 (micro between kept 1.35 and rejected 1.30 — exact sweet spot) | 878 | 371 | 869 | 376 | 869 | 376 | 7039 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc+0 sm-1 |
| FU-V5 | F-ish bypassMinScale 0.65→0.55 (step 1 — mid between 0.65 safe and 0.50 collision) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-V6 | F-ish bypassMinScale 0.65→0.50 (retest — was KEEP+1 but caused collision; try from clean 0.65 baseline) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | -2 | ❌ REJECT | Δ-2. Figure-ish: acc-2 sm+0 |
| FU-V7 | F-ish bypassMinScale 0.65→0.45 (aggressive — only if 0.55 is safe) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | -2 | ❌ REJECT | Δ-2. Figure-ish: acc-2 sm+0 |
| FU-W1 | F-ish [dPB→0.45 + kPH→0.10] (bypass trend + heading reduction) | 878 | 371 | 870 | 377 | 869 | 376 | 6441 | -599 | ❌ REJECT(COLLISION) | Δ-599. Figure-ish: acc+1 sm+0 |
| FU-W2 | F-ish [dPB→0.45 + bypassMinScale→0.45] (obstacle pair — both bypass params) | 878 | 371 | 873 | 377 | 869 | 376 | 6444 | -596 | ❌ REJECT(COLLISION) | Δ-596. Figure-ish: acc+4 sm+0 |
| FU-W3 | F-ish [dPB→0.45 + kH→1.30] (bypass blend + heading reduction) | 878 | 371 | 871 | 377 | 869 | 376 | 6442 | -598 | ❌ REJECT(COLLISION) | Δ-598. Figure-ish: acc+2 sm+0 |
| FU-W4 | F-ish [dPB→0.50 + kPH→0.10] (higher bypass blend + heading reduction) | 878 | 371 | 869 | 376 | 869 | 376 | 5839 | -1201 | ❌ REJECT(COLLISION) | Δ-1201. Figure-ish: acc+0 sm-1 |
| FU-W5 | F-ish [kPH→0.10 + kH→1.30] (double heading reduction — both heading params pushed) | 878 | 371 | 867 | 376 | 869 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-2 sm-1 |
| FU-W6 | F-ish [kPH→0.10 + bypassMinScale→0.45] (heading + tighter bypass min) | 878 | 371 | 866 | 376 | 869 | 376 | 7036 | -4 | ❌ REJECT | Δ-4. Figure-ish: acc-3 sm-1 |
| FU-W7 | F-ish [kH→1.30 + bypassMinScale→0.45] (heading reduction + tighter bypass aim) | 878 | 371 | 869 | 376 | 869 | 376 | 7039 | -1 | ❌ REJECT | Δ-1. Figure-ish: acc+0 sm-1 |
| FU-W8 | F-ish [dPB→0.45 + vSoft→0.60] (bypass + softer CT at low speed) | 878 | 371 | 872 | 377 | 869 | 376 | 6443 | -597 | ❌ REJECT(COLLISION) | Δ-597. Figure-ish: acc+3 sm+0 |
| FU-W9 | F-ish [kPH→0.10 + vSoft→0.60] (heading reduction + softer CT — complementary pair) | 878 | 371 | 867 | 376 | 869 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-2 sm-1 |
| FU-W10 | F-ish [dPB→0.50 + bypassMinScale→0.45] (higher bypass blend + tighter min) | 878 | 371 | 873 | 377 | 869 | 376 | 5844 | -1196 | ❌ REJECT(COLLISION) | Δ-1196. Figure-ish: acc+4 sm+0 |
| FU-X1 | GP [kH→1.43 + steeringScale→0.49] (heading + steering micro fine-tune pair) | 878 | 371 | 869 | 377 | 868 | 376 | 7039 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-X2 | GP [kH→1.43 + kPH→0.04] (double heading reduction — kH and kPH both pushed) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FU-X3 | GP [steeringScale→0.49 + kPH→0.04] (steering fine-tune + heading-prop pair) | 878 | 371 | 869 | 377 | 868 | 375 | 7038 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-X4 | GP [vMaxCap→5.3 + steeringScale→0.49] (speed ceiling + steering fine-tune) | 878 | 371 | 869 | 377 | 865 | 376 | 7036 | -4 | ❌ REJECT | Δ-4. Grand Prix: acc-4 sm+0 |
| FU-X5 | GP [vMaxCap→5.3 + kH→1.43] (speed ceiling + heading fine-tune) | 878 | 371 | 869 | 377 | 865 | 376 | 7036 | -4 | ❌ REJECT | Δ-4. Grand Prix: acc-4 sm+0 |
| FU-X6 | GP [vMaxCap→5.3 + kPH→0.04] (speed ceiling + heading-prop reduction) | 878 | 371 | 869 | 377 | 866 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-3 sm+0 |
| FU-X7 | GP [betaSpeed→0.05 + kPH→0.04] (speed smoothing below default + heading-prop pair) | 878 | 371 | 869 | 377 | 863 | 376 | 7034 | -6 | ❌ REJECT | Δ-6. Grand Prix: acc-6 sm+0 |
| FU-X8 | GP [betaHeading→0.30 + steeringScale→0.49] (more heading smoothing + tighter steering) | 878 | 371 | 869 | 377 | 869 | 375 | 7039 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-X9 | GP [betaHeading→0.30 + kH→1.43] (more heading smoothing + heading reduction — synergy?) | 878 | 371 | 869 | 377 | 869 | 375 | 7039 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc+0 sm-1 |
| FU-X10 | S-Curve [dPB→0.35 + bypassMinScale→0.50] (S-Curve obstacle 2-param combo — if T-series wins) | 874 | 370 | 869 | 377 | 869 | 376 | 6435 | -605 | ❌ REJECT(COLLISION) | Δ-605. S-Curve: acc-4 sm-1 |
| FU-Y1 | F-ish 3p [dPB→0.45 + kPH→0.10 + bypassMinScale→0.45] (obstacle+heading triple) | 878 | 371 | 871 | 376 | 869 | 376 | 6441 | -599 | ❌ REJECT(COLLISION) | Δ-599. Figure-ish: acc+2 sm-1 |
| FU-Y2 | F-ish 3p [dPB→0.45 + kH→1.30 + kPH→0.10] (bypass + double heading) | 878 | 371 | 870 | 376 | 869 | 376 | 6440 | -600 | ❌ REJECT(COLLISION) | Δ-600. Figure-ish: acc+1 sm-1 |
| FU-Y3 | F-ish 3p [kH→1.30 + kPH→0.10 + bypassMinScale→0.45] (heading pair + bypass min) | 878 | 371 | 868 | 375 | 869 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. Figure-ish: acc-1 sm-2 |
| FU-Y4 | F-ish 3p [dPB→0.50 + kPH→0.10 + bypassMinScale→0.45] (triple with higher dPB) | 878 | 371 | 871 | 376 | 869 | 376 | 5841 | -1199 | ❌ REJECT(COLLISION) | Δ-1199. Figure-ish: acc+2 sm-1 |
| FU-Y5 | F-ish 3p [dPB→0.45 + kPH→0.10 + vSoft→0.60] (bypass + heading + CT triple) | 878 | 371 | 870 | 377 | 869 | 376 | 6441 | -599 | ❌ REJECT(COLLISION) | Δ-599. Figure-ish: acc+1 sm+0 |
| FU-Y6 | GP 3p [kH→1.43 + kPH→0.04 + steeringScale→0.49] (GP heading triple) | 878 | 371 | 869 | 377 | 868 | 376 | 7039 | -1 | ❌ REJECT | Δ-1. Grand Prix: acc-1 sm+0 |
| FU-Y7 | GP 3p [vMaxCap→5.3 + steeringScale→0.49 + kH→1.43] (speed+steering+heading) | 878 | 371 | 869 | 377 | 865 | 377 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-Y8 | GP 3p [vMaxCap→5.3 + kPH→0.04 + betaSpeed→0.05] (speed+heading+smoothing) | 878 | 371 | 869 | 377 | 866 | 376 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-3 sm+0 |
| FU-Y9 | GP 3p [betaHeading→0.30 + kH→1.43 + steeringScale→0.49] (smoothing+heading triple) | 878 | 371 | 869 | 377 | 868 | 375 | 7038 | -2 | ❌ REJECT | Δ-2. Grand Prix: acc-1 sm-1 |
| FU-Y10 | GP 3p [endApproachDist→4.0 + endStopDist→1.5 + betaSpeed→0.05] (endpoint+smoothing) | 878 | 371 | 869 | 377 | 862 | 375 | 7032 | -8 | ❌ REJECT | Δ-8. Grand Prix: acc-7 sm-1 |
| FU-Z1 | F-ish 4p [dPB→0.45+kPH→0.10+kH→1.30+bypassMinScale→0.45] (F-ish 4-param master) | 878 | 371 | 871 | 376 | 869 | 376 | 6441 | -599 | ❌ REJECT(COLLISION) | Δ-599. Figure-ish: acc+2 sm-1 |
| FU-Z2 | F-ish 4p [dPB→0.50+kPH→0.10+kH→1.30+bypassMinScale→0.45] (higher dPB master) | 878 | 371 | 871 | 376 | 869 | 376 | 5841 | -1199 | ❌ REJECT(COLLISION) | Δ-1199. Figure-ish: acc+2 sm-1 |
| FU-Z3 | F-ish 4p [dPB→0.45+kPH→0.10+kH→1.30+vSoft→0.60] (bypass+heading+CT 4-way) | 878 | 371 | 870 | 376 | 869 | 376 | 6440 | -600 | ❌ REJECT(COLLISION) | Δ-600. Figure-ish: acc+1 sm-1 |
| FU-Z4 | GP 4p [kH→1.43+kPH→0.04+steeringScale→0.49+vMaxCap→5.3] (GP 4-param master) | 878 | 371 | 869 | 377 | 865 | 377 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-Z5 | GP 4p [kH→1.43+kPH→0.04+steeringScale→0.49+betaSpeed→0.05] (GP heading+smoothing 4-way) | 878 | 371 | 869 | 377 | 861 | 376 | 7032 | -8 | ❌ REJECT | Δ-8. Grand Prix: acc-8 sm+0 |
| FU-Z6 | GP 4p [vMaxCap→5.3+kH→1.43+kPH→0.04+betaSpeed→0.05] (GP speed+heading+smoothing) | 878 | 371 | 869 | 377 | 865 | 377 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-AA1 | F-ish 5p [dPB→0.45+bypassMinScale→0.45+kH→1.30+kPH→0.10+vSoft→0.60] (F-ish grand finale) | 878 | 371 | 871 | 376 | 869 | 376 | 6441 | -599 | ❌ REJECT(COLLISION) | Δ-599. Figure-ish: acc+2 sm-1 |
| FU-AA2 | F-ish 5p alt [dPB→0.50+bypassMinScale→0.45+kH→1.30+kPH→0.10+vSoft→0.60] (higher dPB finale) | 878 | 371 | 871 | 376 | 869 | 376 | 5841 | -1199 | ❌ REJECT(COLLISION) | Δ-1199. Figure-ish: acc+2 sm-1 |
| FU-AA3 | GP 5p [kH→1.43+kPH→0.04+steeringScale→0.49+vMaxCap→5.3+betaSpeed→0.05] (GP grand finale) | 878 | 371 | 869 | 377 | 865 | 377 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-AA4 | GP 6p [kH→1.43+kPH→0.04+steeringScale→0.49+vMaxCap→5.3+betaSpeed→0.05+betaHeading→0.30] (GP 6-param) | 878 | 371 | 869 | 377 | 865 | 377 | 7037 | -3 | ❌ REJECT | Δ-3. Grand Prix: acc-4 sm+1 |
| FU-AA5 | S-Curve 2p [dPB→0.35+bypassMinScale→0.50] (S-Curve grand finale if T-series wins) | 874 | 370 | 869 | 377 | 869 | 376 | 6435 | -605 | ❌ REJECT(COLLISION) | Δ-605. S-Curve: acc-4 sm-1 |

> **Session ended:** 2026-04-08T16:38:41.507065
> **Final rollingBest:** 7040 (gain +20 vs start 7020)
> **Kept:** 12  |  **Tried:** 150
> **S-Curve:**    acc=878 sm=371
> **Figure-ish:** acc=869 sm=377
> **Grand Prix:**  acc=869 sm=376
| FW-A1 | F-ish forwardWindow 15→10 (smaller: reduce crossover confusion at bowtie intersection) | 878 | 371 | 0 | 0 | 869 | 376 | 4694 | -2346 | ❌ REJECT(COLLISION) | Δ-2346. Figure-ish: acc-869 sm-377 |
| FW-A2 | F-ish forwardWindow 15→8 (aggressive small: tighter nearest-point search on F-ish) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-A3 | F-ish forwardWindow 15→12 (micro step down: between current 15 and safer 10) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-A4 | F-ish forwardWindow 15→20 (larger: better post-bypass rejoin, wider search ahead) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-A5 | F-ish forwardWindow 15→25 (aggressive large: maximum look-ahead on F-ish) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-B1 | GP forwardWindow 15→20 (larger: smoother nearest-point on GP curves) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-B2 | GP forwardWindow 15→25 (aggressive large: maximum look-ahead on GP oval) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-B3 | GP forwardWindow 15→10 (smaller: tighter search on GP — does it help or hurt?) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-C1 | S-Curve forwardWindow 15→20 (larger: better path tracking on S-bends) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-C2 | S-Curve forwardWindow 15→10 (smaller: tighter tracking on S-Curve segments) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-D1 | F-ish backWindow 2→3 (one step more backward tolerance at bowtie crossover) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-D2 | F-ish backWindow 2→4 (more backward tolerance: does it help crossover recovery?) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-E1 | F-ish [forwardWindow→10 + backWindow→3] (tighter forward + slightly wider backward) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-E2 | GP [forwardWindow→20 + backWindow→3] (wider search both directions on GP oval) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |
| FW-E3 | F-ish [forwardWindow→8 + backWindow→4] (very tight forward, wider backward — crossover pair) | 878 | 371 | 869 | 377 | 869 | 376 | 7040 | +0 | ❌ REJECT | Δ+0. no component change |

> **Session ended:** 2026-04-08T22:10:55.496551
> **Final rollingBest:** 7040 (gain +0 vs start 7040)
> **Kept:** 0  |  **Tried:** 165
> **S-Curve:**    acc=878 sm=371
> **Figure-ish:** acc=869 sm=377
> **Grand Prix:**  acc=869 sm=376
