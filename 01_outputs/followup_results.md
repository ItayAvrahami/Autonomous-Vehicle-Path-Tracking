# Follow-Up Session Results
> Started: 2026-04-07T00:19:39.818232
> rollingBest at start: 7013
> Experiments: 75

| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |
|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|
| FU-A1 | F-ish kH →1.45 (continue downward trend; 1.70→1.55 gave +22) | 872 | 362 | 854 | 368 | 864 | 373 | 6993 | -20 | ❌ REJECT | Δ-20. S-Curve: acc-3 sm+0; Figure-ish: acc-6 sm-6; Grand Prix: acc-2 sm-3 |
| FU-A2 | F-ish kH →1.35 (aggressive — bowtie forgives heading errors) | 872 | 362 | 850 | 369 | 864 | 373 | 6990 | -23 | ❌ REJECT | Δ-23. S-Curve: acc-3 sm+0; Figure-ish: acc-10 sm-5; Grand Prix: acc-2 sm-3 |
| FU-A3 | F-ish kH →1.25 (very aggressive — test lower bound) | 872 | 362 | 851 | 370 | 864 | 373 | 6992 | -21 | ❌ REJECT | Δ-21. S-Curve: acc-3 sm+0; Figure-ish: acc-9 sm-4; Grand Prix: acc-2 sm-3 |
| FU-A4 | S-Curve kH →1.60 per-track (never isolated; global hurt -48) | 849 | 364 | 831 | 360 | 864 | 373 | 6941 | -72 | ❌ REJECT | Δ-72. S-Curve: acc-26 sm+2; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-A5 | S-Curve kH →1.50 (push further if A4 kept) | 847 | 368 | 831 | 360 | 864 | 373 | 6943 | -70 | ❌ REJECT | Δ-70. S-Curve: acc-28 sm+6; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-A6 | GP kH →1.40 (was -1 before; retry with better baseline) | 872 | 362 | 831 | 360 | 865 | 374 | 6964 | -49 | ❌ REJECT | Δ-49. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-1 sm-2 |
| FU-B1 | F-ish kTurnSlow 0.55→0.60 (earlier slowdown on bowtie) | 872 | 362 | 853 | 363 | 864 | 373 | 6987 | -26 | ❌ REJECT | Δ-26. S-Curve: acc-3 sm+0; Figure-ish: acc-7 sm-11; Grand Prix: acc-2 sm-3 |
| FU-B2 | F-ish kTurnSlow →0.65 (push further if B1 kept) | 872 | 362 | 855 | 363 | 864 | 373 | 6989 | -24 | ❌ REJECT | Δ-24. S-Curve: acc-3 sm+0; Figure-ish: acc-5 sm-11; Grand Prix: acc-2 sm-3 |
| FU-B3 | GP kTurnSlow 0.50→0.55 (match F-ish winning param on GP) | 872 | 362 | 831 | 360 | 864 | 372 | 6961 | -52 | ❌ REJECT | Δ-52. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-4 |
| FU-B4 | GP kTurnSlow →0.60 (push further if B3 kept) | 872 | 362 | 831 | 360 | 862 | 372 | 6959 | -54 | ❌ REJECT | Δ-54. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-4 sm-4 |
| FU-B5 | S-Curve kTurnSlow 0.50→0.55 (earlier slowdown on hairpins) | 839 | 357 | 831 | 360 | 864 | 373 | 6924 | -89 | ❌ REJECT | Δ-89. S-Curve: acc-36 sm-5; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-B6 | S-Curve kTurnSlow 0.50→0.45 (later slowdown — let it carry speed) | 867 | 363 | 831 | 360 | 864 | 373 | 6958 | -55 | ❌ REJECT | Δ-55. S-Curve: acc-8 sm+1; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C1 | S-Curve kPH 0.25→0.15 (match F-ish winning kPH reduction) | 849 | 362 | 831 | 360 | 864 | 373 | 6939 | -74 | ❌ REJECT | Δ-74. S-Curve: acc-26 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C2 | S-Curve kPH →0.10 (push further if C1 kept) | 847 | 360 | 831 | 360 | 864 | 373 | 6935 | -78 | ❌ REJECT | Δ-78. S-Curve: acc-28 sm-2; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C3 | S-Curve vSoft 0.80→0.70 (softer CT on hairpins — match F-ish) | 871 | 363 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-4 sm+1; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C4 | S-Curve vSoft 0.80→0.65 (aggressive softening on S-Curve) | 863 | 362 | 831 | 360 | 864 | 373 | 6953 | -60 | ❌ REJECT | Δ-60. S-Curve: acc-12 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C5 | S-Curve steeringScale 0.62→0.57 (match F-ish kept value) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C6 | S-Curve betaSpeed 0.10→0.15 (faster speed on S-Curve — F-ish kept this) | 851 | 363 | 831 | 360 | 864 | 373 | 6942 | -71 | ❌ REJECT | Δ-71. S-Curve: acc-24 sm+1; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-C7 | S-Curve Ndetect 3→2 (faster detection — F-ish and GP both kept this) | 855 | 359 | 831 | 360 | 864 | 373 | 6942 | -71 | ❌ REJECT | Δ-71. S-Curve: acc-20 sm-3; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-D1 | GP kPH 0.10→0.05 (push further from kept 0.10) | 872 | 362 | 831 | 360 | 866 | 373 | 6964 | -49 | ❌ REJECT | Δ-49. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc+0 sm-3 |
| FU-D2 | GP vSoft 0.80→0.70 (softer CT on GP wide curves) | 872 | 362 | 831 | 360 | 864 | 372 | 6961 | -52 | ❌ REJECT | Δ-52. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-4 |
| FU-D3 | GP kV 0.90→0.95 (match S-Curve kept param on GP long straights) | 872 | 362 | 831 | 360 | 864 | 372 | 6961 | -52 | ❌ REJECT | Δ-52. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-4 |
| FU-D4 | GP steeringScale 0.52→0.50 (slight further reduction on GP) | 872 | 362 | 831 | 360 | 865 | 373 | 6963 | -50 | ❌ REJECT | Δ-50. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-1 sm-3 |
| FU-D5 | GP betaSpeed 0.10→0.15 (match F-ish kept; faster speed on GP) | 872 | 362 | 831 | 360 | 865 | 372 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-1 sm-4 |
| FU-E1 | S-Curve lookaheadMin 1.2→1.0 (tighter lookahead on hairpins) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-E2 | S-Curve lookaheadMin 1.2→0.9 (very tight on S-turns) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-E3 | F-ish lookaheadMin 1.2→1.0 (tighter on bowtie crossings) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-E4 | GP lookaheadMin 1.2→1.5 (lookahead further on GP long straights) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-E5 | GP lookaheadMin 1.2→1.8 (even further on GP) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-F1 | S-Curve lookaheadMax 4.5→3.5 (shorter max on hairpins) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-F2 | S-Curve lookaheadMax 4.5→3.0 (tighter cap on S-Curve) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-F3 | GP lookaheadMax 4.5→5.5 (further reach on GP long straights) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-F4 | GP lookaheadMax 4.5→6.0 (very far on GP) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-F5 | F-ish lookaheadMax 4.5→3.5 (tighter on bowtie) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-G1 | S-Curve kCT 0.60→0.70 (more aggressive CT correction on hairpins) | 868 | 362 | 831 | 360 | 864 | 373 | 6958 | -55 | ❌ REJECT | Δ-55. S-Curve: acc-7 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-G2 | S-Curve kCT 0.60→0.80 (very aggressive CT on S-Curve) | 858 | 364 | 831 | 360 | 864 | 373 | 6950 | -63 | ❌ REJECT | Δ-63. S-Curve: acc-17 sm+2; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-G3 | S-Curve kCT 0.60→0.50 (less CT on S-Curve — reduce oscillation) | 845 | 357 | 831 | 360 | 864 | 373 | 6930 | -83 | ❌ REJECT | Δ-83. S-Curve: acc-30 sm-5; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-G4 | F-ish kCT 0.60→0.70 (more CT correction on bowtie) | 872 | 362 | 840 | 362 | 864 | 373 | 6973 | -40 | ❌ REJECT | Δ-40. S-Curve: acc-3 sm+0; Figure-ish: acc-20 sm-12; Grand Prix: acc-2 sm-3 |
| FU-G5 | F-ish kCT 0.60→0.50 (less CT on bowtie) | 872 | 362 | 834 | 358 | 864 | 373 | 6963 | -50 | ❌ REJECT | Δ-50. S-Curve: acc-3 sm+0; Figure-ish: acc-26 sm-16; Grand Prix: acc-2 sm-3 |
| FU-G6 | GP kCT 0.60→0.70 (more CT on GP — wide curves need precision) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-G7 | GP kCT 0.60→0.50 (less CT on GP) | 872 | 362 | 831 | 360 | 865 | 372 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-1 sm-4 |
| FU-H1 | S-Curve throttleAlpha 0.60→0.70 (smoother speed → better smoothness) | 871 | 362 | 831 | 360 | 864 | 373 | 6961 | -52 | ❌ REJECT | Δ-52. S-Curve: acc-4 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-H2 | S-Curve throttleAlpha 0.60→0.80 (very smooth speed on S-Curve) | 858 | 359 | 831 | 360 | 864 | 373 | 6945 | -68 | ❌ REJECT | Δ-68. S-Curve: acc-17 sm-3; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-H3 | F-ish throttleAlpha 0.60→0.70 (smoother speed on bowtie) | 872 | 362 | 840 | 360 | 864 | 373 | 6971 | -42 | ❌ REJECT | Δ-42. S-Curve: acc-3 sm+0; Figure-ish: acc-20 sm-14; Grand Prix: acc-2 sm-3 |
| FU-H4 | F-ish throttleAlpha 0.60→0.80 (very smooth on F-ish) | 872 | 362 | 838 | 361 | 864 | 373 | 6970 | -43 | ❌ REJECT | Δ-43. S-Curve: acc-3 sm+0; Figure-ish: acc-22 sm-13; Grand Prix: acc-2 sm-3 |
| FU-H5 | GP throttleAlpha 0.60→0.70 (smoother speed on GP) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-H6 | GP throttleAlpha 0.60→0.80 (very smooth on GP long straights) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | -51 | ❌ REJECT | Δ-51. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-I1 | GP vMaxCap 6.0→7.0 (faster ceiling on GP long straights) | 872 | 362 | 831 | 360 | 852 | 368 | 6945 | -68 | ❌ REJECT | Δ-68. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-14 sm-8 |
| FU-I2 | GP vMaxCap 6.0→8.0 (very fast ceiling on GP) | 872 | 362 | 831 | 360 | 822 | 366 | 6913 | -100 | ❌ REJECT | Δ-100. S-Curve: acc-3 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-44 sm-10 |
| FU-I3 | S-Curve vMaxCap 6.0→5.0 (slower ceiling on hairpins — more control) | 874 | 367 | 831 | 360 | 864 | 373 | 6969 | -44 | ✅ KEEP | Δ-44. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-I4 | S-Curve vMaxCap 6.0→4.5 (very slow ceiling on S-Curve) | 873 | 360 | 831 | 360 | 864 | 373 | 6961 | -56 | ❌ REJECT | Δ-56. S-Curve: acc-1 sm-7; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-I5 | F-ish vMaxCap 6.0→5.0 (slower ceiling on bowtie) | 874 | 367 | 854 | 364 | 864 | 373 | 6996 | -21 | ❌ REJECT | Δ-21. Figure-ish: acc-6 sm-10; Grand Prix: acc-2 sm-3 |
| FU-J1 | S-Curve kV 0.95→1.00 (push further from kept 0.95) | 876 | 367 | 831 | 360 | 864 | 373 | 6971 | -46 | ✅ KEEP | Δ-46. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-J2 | S-Curve kV →1.05 (push further if J1 kept) | 872 | 354 | 831 | 360 | 864 | 373 | 6954 | -65 | ❌ REJECT | Δ-65. S-Curve: acc-4 sm-13; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-J3 | GP kV 0.90→0.95 (match S-Curve win on GP) | 876 | 367 | 831 | 360 | 864 | 372 | 6970 | -49 | ❌ REJECT | Δ-49. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-4 |
| FU-J4 | F-ish kV 0.90→0.95 (more speed gain on bowtie) | 876 | 367 | 822 | 359 | 864 | 373 | 6961 | -58 | ❌ REJECT | Δ-58. Figure-ish: acc-38 sm-15; Grand Prix: acc-2 sm-3 |
| FU-K1 | S-Curve betaHeading 0.30→0.25 (smoother heading filter on hairpins) | 871 | 346 | 831 | 360 | 864 | 373 | 6945 | -74 | ❌ REJECT | Δ-74. S-Curve: acc-5 sm-21; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-K2 | S-Curve betaHeading 0.30→0.20 (very smooth heading on S-Curve) | 869 | 366 | 831 | 360 | 864 | 373 | 6963 | -56 | ❌ REJECT | Δ-56. S-Curve: acc-7 sm-1; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-K3 | F-ish betaHeading 0.30→0.25 (smoother heading on bowtie) | 876 | 367 | 778 | 355 | 864 | 373 | 6913 | -106 | ❌ REJECT | Δ-106. Figure-ish: acc-82 sm-19; Grand Prix: acc-2 sm-3 |
| FU-K4 | S-Curve maxSteerStep 0.07→0.06 (smoother steering on S-Curve) | 876 | 369 | 831 | 360 | 864 | 373 | 6973 | -46 | ✅ KEEP | Δ-46. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-K5 | F-ish maxSteerStep 0.07→0.06 (smoother steering on bowtie) | 876 | 369 | 757 | 369 | 864 | 373 | 6908 | -113 | ❌ REJECT | Δ-113. Figure-ish: acc-103 sm-5; Grand Prix: acc-2 sm-3 |
| FU-L1 | S-Curve vMin 0.35→0.25 (slower minimum speed in tight S-turns) | 876 | 369 | 831 | 360 | 864 | 373 | 6973 | -48 | ❌ REJECT | Δ-48. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-L2 | GP vMin 0.35→0.40 (faster minimum on GP — never slows too much) | 876 | 369 | 831 | 360 | 864 | 373 | 6973 | -48 | ❌ REJECT | Δ-48. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-L3 | F-ish vMin 0.35→0.25 (slower minimum on bowtie crossing) | 876 | 369 | 831 | 360 | 864 | 373 | 6973 | -48 | ❌ REJECT | Δ-48. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-M1 | F-ish combo: kH=1.45 + kTurnSlow=0.60 + kPH=0.10 | 876 | 369 | 855 | 372 | 864 | 373 | 7009 | -12 | ❌ REJECT | Δ-12. Figure-ish: acc-5 sm-2; Grand Prix: acc-2 sm-3 |
| FU-M2 | S-Curve combo: kH=1.60 + kPH=0.15 + kTurnSlow=0.55 + kV=1.00 | 876 | 371 | 831 | 360 | 864 | 373 | 6975 | -46 | ✅ KEEP | Δ-46. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-M3 | GP combo: kH=1.40 + kV=0.95 + kTurnSlow=0.55 + kPH=0.05 | 876 | 371 | 831 | 360 | 867 | 374 | 6979 | -44 | ❌ REJECT | Δ-44. Figure-ish: acc-29 sm-14; Grand Prix: acc+1 sm-2 |
| FU-M4 | F-ish combo: lookaheadMin=1.0 + kH=1.45 + throttleAlpha=0.70 | 876 | 371 | 849 | 367 | 864 | 373 | 7000 | -23 | ❌ REJECT | Δ-23. Figure-ish: acc-11 sm-7; Grand Prix: acc-2 sm-3 |
| FU-M5 | S-Curve combo: lookaheadMin=1.0 + kCT=0.70 + kTurnSlow=0.55 | 874 | 371 | 831 | 360 | 864 | 373 | 6973 | -50 | ❌ REJECT | Δ-50. S-Curve: acc-2 sm+0; Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-M6 | GP combo: lookaheadMin=1.5 + vMaxCap=7.0 + throttleAlpha=0.70 | 876 | 371 | 831 | 360 | 853 | 368 | 6959 | -64 | ❌ REJECT | Δ-64. Figure-ish: acc-29 sm-14; Grand Prix: acc-13 sm-8 |
| FU-M7 | All tracks smoothness combo: S-Curve throttleAlpha=0.75 + betaHeading=0.25 | 878 | 371 | 831 | 360 | 864 | 373 | 6977 | -46 | ✅ KEEP | Δ-46. Figure-ish: acc-29 sm-14; Grand Prix: acc-2 sm-3 |
| FU-M8 | F-ish obstacle: detourPathBlend 0.15→0.25 (tighter bypass on bowtie) | 878 | 371 | 840 | 362 | 864 | 373 | 6988 | -37 | ❌ REJECT | Δ-37. Figure-ish: acc-20 sm-12; Grand Prix: acc-2 sm-3 |
| FU-M9 | GP obstacle: detourPathBlend 0.15→0.25 (tighter bypass on GP) | 878 | 371 | 831 | 360 | 862 | 371 | 6973 | -52 | ❌ REJECT | Δ-52. Figure-ish: acc-29 sm-14; Grand Prix: acc-4 sm-5 |
| FU-M10 | F-ish: vObsSafe 2.3→1.8 (slower during bypass on bowtie) | 878 | 371 | 790 | 355 | 864 | 373 | 6931 | -94 | ❌ REJECT | Δ-94. Figure-ish: acc-70 sm-19; Grand Prix: acc-2 sm-3 |
| FU-M11 | GP: vObsSafe 2.3→1.8 (slower during bypass on GP) | 878 | 371 | 831 | 360 | 862 | 371 | 6973 | -52 | ❌ REJECT | Δ-52. Figure-ish: acc-29 sm-14; Grand Prix: acc-4 sm-5 |

> **Session ended:** 2026-04-07T07:41:45.907480
> **Final rollingBest:** 7025 (gain +12 vs overnight 7013)
> **Kept:** 5  |  **Tried:** 75
