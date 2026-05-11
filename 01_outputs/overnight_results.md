# Overnight Session Results (v2)
> Started: 2026-04-06T00:53:16.984605
> rollingBest at start: 6987
> Experiments queued: 142

| # | Change | S-acc | S-smooth | F-acc | F-smooth | GP-acc | GP-smooth | Total | Δ | Decision | Insight |
|---|--------|-------|---------|-------|---------|--------|----------|-------|---|----------|--------|
| P4-H4 | GP lookaheadScale 1.0→1.05 (wider target on GP straights) | 872 | 362 | 857 | 361 | 862 | 372 | 6986 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc-1 sm+0 |
| P4-H5 | Figure-ish lookaheadScale 1.0→1.05 (wider target on dense bowtie) | 872 | 362 | 772 | 361 | 863 | 372 | 6902 | -85 | ❌ REJECT | ❌ REJECT Δ-85. Figure-ish: acc-85 sm+0 |
| P4-H23 | S-Curve lookaheadScale 1.0→0.95 (tighter target on hairpins) | 838 | 357 | 857 | 361 | 863 | 372 | 6948 | -39 | ❌ REJECT | ❌ REJECT Δ-39. S-Curve: acc-34 sm-5 |
| P4-H24 | GP lookaheadScale 1.0→1.10 (push further if H4 rejected) | 872 | 362 | 857 | 361 | 860 | 372 | 6984 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-3 sm+0 |
| P4-H25 | GP lookaheadScale 1.0→0.95 (shorter on GP curves) | 872 | 362 | 857 | 361 | 864 | 373 | 6989 | +2 | ✅ KEEP | ✅ KEEP Δ+2. no component change |
| P4-H26 | Figure-ish lookaheadScale 1.0→0.95 (tighter on bowtie — was +0 at 1.05) | 872 | 362 | 802 | 362 | 864 | 373 | 6935 | -54 | ❌ REJECT | ❌ REJECT Δ-54. Figure-ish: acc-55 sm+1 |
| P4-H6 | Figure-ish alphaOffset universal -0.08→isolated -0.10 | 872 | 362 | 832 | 364 | 864 | 373 | 6967 | -22 | ❌ REJECT | ❌ REJECT Δ-22. Figure-ish: acc-25 sm+3 |
| P4-H53 | S-Curve alphaOffset -0.10→-0.12 (more smoothing on S-Curve) | 839 | 362 | 857 | 361 | 864 | 373 | 6956 | -33 | ❌ REJECT | ❌ REJECT Δ-33. S-Curve: acc-33 sm+0 |
| P4-H7 | GP throttleAlpha 0.60→0.65 (responsive on GP speed changes) | 872 | 362 | 857 | 361 | 864 | 373 | 6989 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H8 | Figure-ish throttleAlpha 0.60→0.65 (complex speed at bowtie crossover) | 872 | 362 | 850 | 360 | 864 | 373 | 6981 | -8 | ❌ REJECT | ❌ REJECT Δ-8. Figure-ish: acc-7 sm-1 |
| P4-H27 | S-Curve throttleAlpha 0.60→0.55 (slightly calmer on hairpins) | 867 | 361 | 857 | 361 | 864 | 373 | 6983 | -6 | ❌ REJECT | ❌ REJECT Δ-6. S-Curve: acc-5 sm-1 |
| P4-H28_t | S-Curve throttleAlpha 0.60→0.70 (more responsive on S-Curve) | 871 | 362 | 857 | 361 | 864 | 373 | 6988 | -1 | ❌ REJECT | ❌ REJECT Δ-1. S-Curve: acc-1 sm+0 |
| P4-H29 | Figure-ish throttleAlpha 0.60→0.70 (even more responsive on bowtie) | 872 | 362 | 851 | 361 | 864 | 373 | 6983 | -6 | ❌ REJECT | ❌ REJECT Δ-6. Figure-ish: acc-6 sm+0 |

> **Session ended:** 2026-04-06T02:10:09.887440
> **Final rollingBest:** 6989 (started 6987, gain +2)
> **Kept:** 1  |  **Tried:** 13  |  **Skipped:** 0
| P4-H30 | GP throttleAlpha 0.60→0.70 (more aggressive on GP) | 872 | 362 | 857 | 361 | 864 | 373 | 6989 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Grand Prix: acc+1 sm+1 |
| P4-H31 | S-Curve kLookSpeed 0.20→0.15 (less speed-dep lookahead; fewer hairpin cuts) | 800 | 356 | 857 | 361 | 864 | 373 | 6911 | -78 | ❌ REJECT | ❌ REJECT Δ-78. S-Curve: acc-72 sm-6; Grand Prix: acc+1 sm+1 |
| P4-H32 | S-Curve kLookSpeed 0.20→0.25 (more speed-dep lookahead on S-Curve) | 855 | 366 | 857 | 361 | 864 | 373 | 6976 | -13 | ❌ REJECT | ❌ REJECT Δ-13. S-Curve: acc-17 sm+4; Grand Prix: acc+1 sm+1 |
| P4-H33 | Figure-ish kLookSpeed 0.20→0.15 (less speed-dep on dense bowtie) | 872 | 362 | 681 | 362 | 864 | 373 | 6814 | -175 | ❌ REJECT | ❌ REJECT Δ-175. Figure-ish: acc-176 sm+1; Grand Prix: acc+1 sm+1 |
| P4-H34 | Figure-ish kLookSpeed 0.20→0.25 (more speed-dep on bowtie) | 872 | 362 | 790 | 364 | 864 | 373 | 6925 | -64 | ❌ REJECT | ❌ REJECT Δ-64. Figure-ish: acc-67 sm+3; Grand Prix: acc+1 sm+1 |
| P4-H35 | GP kLookSpeed 0.20→0.25 (more speed-dep on GP long straights) | 872 | 362 | 857 | 361 | 859 | 372 | 6983 | -6 | ❌ REJECT | ❌ REJECT Δ-6. Grand Prix: acc-4 sm+0 |
| P4-H36 | GP kLookSpeed 0.20→0.30 (large boost on GP) | 872 | 362 | 857 | 361 | 848 | 371 | 6971 | -18 | ❌ REJECT | ❌ REJECT Δ-18. Grand Prix: acc-15 sm-1 |
| P4-H37 | S-Curve betaPos 0.20→0.15 (smoother position estimate on hairpins) | 819 | 367 | 857 | 361 | 864 | 373 | 6941 | -48 | ❌ REJECT | ❌ REJECT Δ-48. S-Curve: acc-53 sm+5; Grand Prix: acc+1 sm+1 |
| P4-H38 | S-Curve betaPos 0.20→0.25 (faster position on S-Curve) | 859 | 358 | 857 | 361 | 864 | 373 | 6972 | -17 | ❌ REJECT | ❌ REJECT Δ-17. S-Curve: acc-13 sm-4; Grand Prix: acc+1 sm+1 |
| P4-H39 | Figure-ish betaPos 0.20→0.15 (smoother position on bowtie) | 872 | 362 | 735 | 367 | 864 | 373 | 6873 | -116 | ❌ REJECT | ❌ REJECT Δ-116. Figure-ish: acc-122 sm+6; Grand Prix: acc+1 sm+1 |
| P4-H40 | GP betaPos 0.20→0.15 (smoother position on GP) | 872 | 362 | 857 | 361 | 861 | 371 | 6984 | -5 | ❌ REJECT | ❌ REJECT Δ-5. Grand Prix: acc-2 sm-1 |
| P4-H42 | S-Curve betaSpeed 0.10→0.08 (smoother speed on tight S-turns) | 789 | 355 | 857 | 361 | 864 | 373 | 6899 | -90 | ❌ REJECT | ❌ REJECT Δ-90. S-Curve: acc-83 sm-7; Grand Prix: acc+1 sm+1 |
| P4-H42 | S-Curve betaSpeed 0.10→0.08 (smoother speed on tight S-turns) | 789 | 355 | 0 | 0 | 0 | 0 | 2244 | -4745 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-4745. S-Curve: acc-83 sm-7; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H43 | S-Curve betaSpeed 0.10→0.15 (faster speed on S-Curve) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H44 | Figure-ish betaSpeed 0.10→0.15 (faster speed on bowtie transitions) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H45 | GP betaSpeed 0.10→0.15 (faster speed response on GP) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H46 | GP betaSpeed 0.10→0.20 (even faster speed on GP long straights) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H47 | S-Curve forwardWindow 15→12 (tighter candidate window on hairpins) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H48 | S-Curve forwardWindow 15→18 (wider window on S-Curve) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H49 | Figure-ish forwardWindow 15→12 (tighter on dense bowtie to avoid branch jump) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H50 | Figure-ish forwardWindow 15→18 (wider window on bowtie) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H51 | GP forwardWindow 15→18 (wider window for GP long straights) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H52 | GP forwardWindow 15→20 (even wider on GP) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H9 | GP maxSteerStep 0.07→0.06 (catastrophic globally due to hairpins; GP has NONE) | 872 | 362 | 0 | 0 | 0 | 0 | 2334 | -4655 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-4655. Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H54 | GP maxSteerStep 0.07→0.065 (half step — safer intermediate) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H55 | S-Curve maxSteerStep 0.07→0.08 (P3-H9 rejected at 0.08; retrying fresh) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |
| P4-H10 | GP kH 1.55→1.50 (reduce heading aggression on GP smooth curves) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6989 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-6989. S-Curve: acc-872 sm-362; Figure-ish: acc-857 sm-361; Grand Prix: acc-863 sm-372 |

> **Session ended:** 2026-04-06T12:16:28.094893
> **Final rollingBest:** 6989 (started 6987, gain +2)
> **Kept:** 0  |  **Tried:** 15  |  **Skipped:** 0
| P4-H42 | S-Curve betaSpeed 0.10→0.08 (smoother speed on tight S-turns) | 789 | 355 | 857 | 361 | 864 | 373 | 6899 | -90 | ❌ REJECT | ❌ REJECT Δ-90. S-Curve: acc-83 sm-7; Grand Prix: acc+1 sm+1 |
| P4-H42 | S-Curve betaSpeed 0.10→0.08 (smoother speed on tight S-turns) | 789 | 355 | 857 | 361 | 864 | 373 | 6899 | -90 | ❌ REJECT | ❌ REJECT Δ-90. S-Curve: acc-83 sm-7; Grand Prix: acc+1 sm+1 |
| P4-H43 | S-Curve betaSpeed 0.10→0.15 (faster speed on S-Curve) | 851 | 363 | 857 | 361 | 864 | 373 | 6969 | -20 | ❌ REJECT | ❌ REJECT Δ-20. S-Curve: acc-21 sm+1; Grand Prix: acc+1 sm+1 |
| P4-H44 | Figure-ish betaSpeed 0.10→0.15 (faster speed on bowtie transitions) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +8 | ✅ KEEP | ✅ KEEP Δ+8. no component change |
| P4-H45 | GP betaSpeed 0.10→0.15 (faster speed response on GP) | 872 | 362 | 831 | 360 | 865 | 372 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Grand Prix: acc+1 sm-1 |
| P4-H46 | GP betaSpeed 0.10→0.20 (even faster speed on GP long straights) | 872 | 362 | 831 | 360 | 865 | 372 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Grand Prix: acc+1 sm-1 |
| P4-H47 | S-Curve forwardWindow 15→12 (tighter candidate window on hairpins) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H48 | S-Curve forwardWindow 15→18 (wider window on S-Curve) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H49 | Figure-ish forwardWindow 15→12 (tighter on dense bowtie to avoid branch jump) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H50 | Figure-ish forwardWindow 15→18 (wider window on bowtie) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H51 | GP forwardWindow 15→18 (wider window for GP long straights) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H52 | GP forwardWindow 15→20 (even wider on GP) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H9 | GP maxSteerStep 0.07→0.06 (catastrophic globally due to hairpins; GP has NONE) | 872 | 362 | 831 | 360 | 860 | 375 | 6960 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Grand Prix: acc-4 sm+2 |
| P4-H54 | GP maxSteerStep 0.07→0.065 (half step — safer intermediate) | 872 | 362 | 831 | 360 | 864 | 373 | 6962 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H55 | S-Curve maxSteerStep 0.07→0.08 (P3-H9 rejected at 0.08; retrying fresh) | 862 | 364 | 831 | 360 | 864 | 373 | 6954 | -8 | ❌ REJECT | ❌ REJECT Δ-8. S-Curve: acc-10 sm+2 |
| P4-H10 | GP kH 1.55→1.50 (reduce heading aggression on GP smooth curves) | 872 | 362 | 831 | 360 | 865 | 373 | 6963 | +1 | ✅ KEEP | ✅ KEEP Δ+1. no component change |
| P4-H11 | GP kH →1.45 (push lower; applies from current kH state) | 872 | 362 | 831 | 360 | 866 | 374 | 6965 | +2 | ✅ KEEP | ✅ KEEP Δ+2. no component change |
| P4-H56 | GP kH →1.40 (aggressive kH reduction on GP) | 872 | 362 | 831 | 360 | 865 | 374 | 6964 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc-1 sm+0 |
| P4-H12 | Figure-ish kH 1.70→1.65 (H28 showed F-ish+7 from kH reduction; isolated) | 872 | 362 | 843 | 364 | 866 | 374 | 6981 | +16 | ✅ KEEP | ✅ KEEP Δ+16. no component change |
| P4-H13 | Figure-ish kH →1.60 (push lower; from current kH state) | 872 | 362 | 842 | 365 | 866 | 374 | 6981 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Figure-ish: acc-1 sm+1 |
| P4-H57 | Figure-ish kH →1.55 (further reduction) | 872 | 362 | 847 | 366 | 866 | 374 | 6987 | +6 | ✅ KEEP | ✅ KEEP Δ+6. no component change |
| P4-H58 | S-Curve kH 1.70→1.65 (tiny step — very risky but isolated) | 859 | 365 | 847 | 366 | 866 | 374 | 6977 | -10 | ❌ REJECT | ❌ REJECT Δ-10. S-Curve: acc-13 sm+3 |
| P4-H16 | S-Curve kPH 0.25→0.30 (more path-heading correction on tight S-turns) | 849 | 356 | 847 | 366 | 866 | 374 | 6958 | -29 | ❌ REJECT | ❌ REJECT Δ-29. S-Curve: acc-23 sm-6 |
| P4-H59 | S-Curve kPH 0.25→0.20 (globally neutral; per-track lower for S-Curve) | 848 | 360 | 847 | 366 | 866 | 374 | 6961 | -26 | ❌ REJECT | ❌ REJECT Δ-26. S-Curve: acc-24 sm-2 |
| P4-H15 | Figure-ish kPH 0.25→0.20 (reduce path-heading oscillation on bowtie) | 872 | 362 | 839 | 368 | 866 | 374 | 6981 | -6 | ❌ REJECT | ❌ REJECT Δ-6. Figure-ish: acc-8 sm+2 |
| P4-H60 | Figure-ish kPH 0.25→0.15 (aggressive reduction on bowtie) | 872 | 362 | 852 | 370 | 866 | 374 | 6996 | +9 | ✅ KEEP | ✅ KEEP Δ+9. no component change |
| P4-H20 | GP kPH 0.15→0.10 (lower from current 0.15 state) | 872 | 362 | 852 | 370 | 867 | 374 | 6997 | +1 | ✅ KEEP | ✅ KEEP Δ+1. no component change |
| P4-H61 | GP kPH 0.15→0.20 (increase from current 0.15 — might help accuracy) | 872 | 362 | 852 | 370 | 864 | 373 | 6993 | -4 | ❌ REJECT | ❌ REJECT Δ-4. Grand Prix: acc-3 sm-1 |
| P4-H14 | Figure-ish vSoft 0.70→0.65 (H25 hurt S-Curve -9; F-ish isolated test) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +1 | ✅ KEEP | ✅ KEEP Δ+1. no component change |
| P4-H62 | Figure-ish vSoft 0.70→0.60 (more aggressive CT at low speed on bowtie) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H63 | Figure-ish vSoft 0.70→0.75 (less CT at low speed on bowtie — mild increase) | 872 | 362 | 852 | 370 | 867 | 374 | 6997 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Figure-ish: acc-1 sm+0 |
| P4-H64 | GP vSoft 0.80→0.75 (globally rejected; GP wide curves may tolerate it) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H65 | GP vSoft 0.80→0.70 (more CT at low speed on GP) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H66 | S-Curve vSoft 0.80→0.85 (less CT at low speed — never tried HIGHER globally) | 857 | 358 | 853 | 370 | 867 | 374 | 6979 | -19 | ❌ REJECT | ❌ REJECT Δ-19. S-Curve: acc-15 sm-4 |
| P4-H67 | S-Curve vSoft 0.80→0.90 (even less CT — hairpins may benefit) | 859 | 358 | 853 | 370 | 867 | 374 | 6981 | -17 | ❌ REJECT | ❌ REJECT Δ-17. S-Curve: acc-13 sm-4 |
| P4-H68 | GP kCT 0.60→0.55 (less cross-track aggression → smoother GP arcs) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H69 | GP kCT 0.60→0.50 (more aggressive reduction on GP) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H70 | Figure-ish kCT 0.60→0.55 (P3-H8 tried 0.65→-5; try LOWER direction) | 872 | 362 | 851 | 370 | 867 | 374 | 6996 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc-2 sm+0 |
| P4-H71 | S-Curve kCT 0.60→0.55 (P3-H4 tried 0.65→-9; try LOWER on S-Curve) | 864 | 361 | 853 | 370 | 867 | 374 | 6989 | -9 | ❌ REJECT | ❌ REJECT Δ-9. S-Curve: acc-8 sm-1 |
| P4-H19 | GP steeringScale 0.52→0.50 (push lower for more smooth) | 872 | 362 | 853 | 370 | 867 | 374 | 6998 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H72 | GP steeringScale 0.52→0.48 (aggressive push on GP) | 872 | 362 | 853 | 370 | 864 | 375 | 6996 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Grand Prix: acc-3 sm+1 |
| P4-H22 | Figure-ish steeringScale 0.62→0.59 (slight reduction for F-ish) | 872 | 362 | 853 | 371 | 867 | 374 | 6999 | +1 | ✅ KEEP | ✅ KEEP Δ+1. no component change |
| P4-H73 | Figure-ish steeringScale 0.62→0.57 (match GP proven value in F-ish isolation) | 872 | 362 | 855 | 372 | 867 | 374 | 7002 | +3 | ✅ KEEP | ✅ KEEP Δ+3. no component change |
| P4-H74 | S-Curve steeringScale 0.62→0.60 (tiny reduction — H16 globally +1 noise) | 860 | 365 | 855 | 372 | 867 | 374 | 6993 | -9 | ❌ REJECT | ❌ REJECT Δ-9. S-Curve: acc-12 sm+3 |
| P4-H17 | GP alphaOffset -0.10→-0.12 (more smoothing on GP in isolation) | 872 | 362 | 855 | 372 | 863 | 375 | 6999 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-4 sm+1 |
| P4-H75 | S-Curve kTurnSlow 0.50→0.55 (slightly earlier slowdown on S-turns) | 839 | 357 | 855 | 372 | 867 | 374 | 6964 | -38 | ❌ REJECT | ❌ REJECT Δ-38. S-Curve: acc-33 sm-5 |
| P4-H76 | GP kTurnSlow 0.50→0.55 (slightly earlier slowdown on GP curves) | 872 | 362 | 855 | 372 | 866 | 373 | 7000 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Grand Prix: acc-1 sm-1 |
| P4-H77 | Figure-ish kTurnSlow 0.50→0.55 (slightly earlier slowdown on bowtie) | 872 | 362 | 860 | 372 | 867 | 374 | 7007 | +5 | ✅ KEEP | ✅ KEEP Δ+5. no component change |
| P4-H78 | GP kV 0.90→1.00 (more speed P-gain on GP long straights) | 872 | 362 | 860 | 372 | 866 | 373 | 7005 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Grand Prix: acc-1 sm-1 |
| P4-H79 | S-Curve kV 0.90→0.95 (slightly more speed P-gain on S-Curve) | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | +3 | ✅ KEEP | ✅ KEEP Δ+3. no component change |
| P4-H80 | S-Curve betaHeading 0.30→0.28 (tiny step; 0.25 was catastrophic globally) | 867 | 361 | 860 | 372 | 867 | 374 | 7001 | -9 | ❌ REJECT | ❌ REJECT Δ-9. S-Curve: acc-8 sm-1 |
| P4-H81 | Figure-ish detourPathBlend 0.15→0.20 (tighter bypass arc → less acc loss) | 875 | 362 | 857 | 372 | 867 | 374 | 7007 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Figure-ish: acc-3 sm+0 |
| P4-H82 | Figure-ish detourPathBlend 0.15→0.25 (even tighter bypass on F-ish) | 875 | 362 | 858 | 372 | 867 | 374 | 7008 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc-2 sm+0 |
| P4-H83 | GP detourPathBlend 0.15→0.20 (tighter bypass arc on GP) | 875 | 362 | 860 | 372 | 867 | 373 | 7009 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc+0 sm-1 |
| P4-H84 | GP detourPathBlend 0.15→0.25 (even tighter on GP) | 875 | 362 | 860 | 372 | 863 | 374 | 7006 | -4 | ❌ REJECT | ❌ REJECT Δ-4. Grand Prix: acc-4 sm+0 |
| P4-H85 | Figure-ish rejoinTicks 20→15 (faster rejoin → more time on correct path) | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H86 | Figure-ish rejoinTicks 20→25 (slower rejoin → more stable transition) | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H87 | GP rejoinTicks 20→15 (faster rejoin on GP) | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H88 | GP rejoinTicks 20→25 (slower but more stable rejoin on GP) | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H89 | Figure-ish vObsSafe 2.3→2.0 (faster near obstacles → less decel loss) | 875 | 362 | 860 | 371 | 867 | 374 | 7009 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Figure-ish: acc+0 sm-1 |
| P4-H90 | Figure-ish vObsSafe 2.3→2.6 (slower near obstacles → safer bypass) | 875 | 362 | 859 | 370 | 867 | 374 | 7007 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Figure-ish: acc-1 sm-2 |
| P4-H91 | GP vObsSafe 2.3→2.0 (faster near GP obstacles) | 875 | 362 | 860 | 372 | 865 | 373 | 7007 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-2 sm-1 |
| P4-H92 | GP vObsSafe 2.3→2.6 (slower near GP obstacles) | 875 | 362 | 860 | 372 | 864 | 372 | 7005 | -5 | ❌ REJECT | ❌ REJECT Δ-5. Grand Prix: acc-3 sm-2 |
| P4-H93 | Figure-ish Ndetect 3→2 (faster detection → shorter bypass duration) | 875 | 362 | 860 | 374 | 867 | 374 | 7012 | +2 | ✅ KEEP | ✅ KEEP Δ+2. no component change |
| P4-H94 | Figure-ish Ndetect 3→4 (slower detection → only trigger on clear obstacle) | 875 | 362 | 860 | 372 | 867 | 374 | 7010 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc+0 sm-2 |
| P4-H95 | GP Ndetect 3→2 (faster obstacle detection on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +1 | ✅ KEEP | ✅ KEEP Δ+1. no component change |
| P4-H96 | GP Ndetect 3→4 (slower detection on GP) | 875 | 362 | 860 | 374 | 866 | 373 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc+0 sm-3 |
| P4-H97 | Figure-ish corridorHalfWidth 1.2→1.1 (narrower detection corridor; H_OBS1 tried 0.90→collision) | 875 | 362 | 860 | 374 | 0 | 0 | 4671 | -2342 | ❌ REJECT(COLLISION) | ❌ REJECT(COLLISION) Δ-2342. Grand Prix: acc-866 sm-376 |
| P4-H98 | GP corridorHalfWidth 1.2→1.1 (narrower detection on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H99 | GP corridorHalfWidth 1.2→1.3 (wider detection → enter detour earlier) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H100 | Figure-ish obsLookDist 5.0→4.0 (detect obstacles closer; less early distraction) | 875 | 362 | 858 | 371 | 866 | 376 | 7008 | -5 | ❌ REJECT | ❌ REJECT Δ-5. Figure-ish: acc-2 sm-3 |
| P4-H101 | Figure-ish obsLookDist 5.0→6.0 (detect obstacles farther → more planning time) | 875 | 362 | 850 | 372 | 866 | 376 | 7001 | -12 | ❌ REJECT | ❌ REJECT Δ-12. Figure-ish: acc-10 sm-2 |
| P4-H102 | GP obsLookDist 5.0→6.0 (earlier obstacle detection on GP long straights) | 875 | 362 | 860 | 374 | 853 | 374 | 6998 | -15 | ❌ REJECT | ❌ REJECT Δ-15. Grand Prix: acc-13 sm-2 |
| P4-H103 | Figure-ish detourForward 1.0→1.2 (more forward push during bypass) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H104 | GP detourForward 1.0→1.2 (more forward push during GP bypass) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H105 | Figure-ish bypassMaxScale 1.35→1.25 (tighter aim; H43b globally -48; per-track test) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H106 | GP bypassMaxScale 1.35→1.25 (tighter aim on GP) | 875 | 362 | 860 | 374 | 866 | 375 | 7012 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc+0 sm-1 |
| P4-H107 | Figure-ish rejoinCTThresh 0.6→0.4 (exit rejoin earlier when near path) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H108 | GP rejoinCTThresh 0.6→0.4 (earlier rejoin exit on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H109 | Figure-ish modeTimeoutTicks 90→60 (shorter failsafe reset in detour) | 875 | 362 | 860 | 373 | 866 | 376 | 7012 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Figure-ish: acc+0 sm-1 |
| P4-H110 | GP modeTimeoutTicks 90→60 (shorter failsafe on GP) | 875 | 362 | 860 | 374 | 866 | 373 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc+0 sm-3 |
| P4-H111 | GP steeringScale 0.52→0.45 (aggressive push; GP wide curves might handle it) | 875 | 362 | 860 | 374 | 861 | 378 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-5 sm+2 |
| P4-H112 | GP turnRef 1.1→1.0 (slightly earlier slowdown on GP curves only) | 875 | 362 | 860 | 374 | 866 | 375 | 7012 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc+0 sm-1 |
| P4-H113 | S-Curve turnRef 1.1→1.2 (later slowdown trigger on S-Curve) | 859 | 365 | 860 | 374 | 866 | 376 | 7000 | -13 | ❌ REJECT | ❌ REJECT Δ-13. S-Curve: acc-16 sm+3 |
| P4-H114 | Figure-ish backWindow 2→3 (slightly more backward search on dense bowtie) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H115 | GP backWindow 2→3 (slightly more backward search on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H116 | Figure-ish rejoinMinIndexAdvance 2→3 (require more forward progress before rejoin exit) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H117 | GP rejoinMinIndexAdvance 2→1 (exit rejoin sooner on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-H118 | GP vMaxCap 6.0→6.5 (allow faster on GP long straights) | 875 | 362 | 860 | 374 | 860 | 374 | 7005 | -8 | ❌ REJECT | ❌ REJECT Δ-8. Grand Prix: acc-6 sm-2 |
| P4-H119 | GP vMaxCap 6.0→5.5 (slightly slower on GP → more accuracy) | 875 | 362 | 860 | 374 | 867 | 375 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Grand Prix: acc+1 sm-1 |
| P4-H120 | GP safetyMargin 0.40→0.38 (tiny reduction; GP wider bypass geometry) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-E1 | GP combo: maxSteerStep=0.06 + steeringScale=0.50 + kH=1.45 | 875 | 362 | 860 | 374 | 863 | 378 | 7012 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc-3 sm+2 |
| P4-E2 | GP combo: maxSteerStep=0.06 + steeringScale=0.52 + alphaOffset=-0.12 | 875 | 362 | 860 | 374 | 859 | 378 | 7008 | -5 | ❌ REJECT | ❌ REJECT Δ-5. Grand Prix: acc-7 sm+2 |
| P4-E3 | GP obstacle combo: detourPathBlend=0.20 + rejoinTicks=15 + vObsSafe=2.0 | 875 | 362 | 860 | 374 | 865 | 375 | 7011 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Grand Prix: acc-1 sm-1 |
| P4-E4 | F-ish combo: kH=1.60 + kPH=0.20 (H28 showed both together helped F-ish +7) | 875 | 362 | 859 | 372 | 866 | 376 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Figure-ish: acc-1 sm-2 |
| P4-E5 | F-ish combo: kH=1.60 + vSoft=0.65 (lower kH + more CT at low speed) | 875 | 362 | 861 | 373 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Figure-ish: acc+1 sm-1 |
| P4-E6 | F-ish obstacle combo: detourPathBlend=0.20 + rejoinTicks=15 + Ndetect=2 | 875 | 362 | 858 | 373 | 866 | 376 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Figure-ish: acc-2 sm-1 |
| P4-E7 | S-Curve combo: kLookSpeed=0.15 + kPH=0.30 + betaPos=0.15 | 806 | 367 | 860 | 374 | 866 | 376 | 6949 | -64 | ❌ REJECT | ❌ REJECT Δ-64. S-Curve: acc-69 sm+5 |
| P4-E8 | S-Curve combo: alphaOffset=-0.12 + betaPos=0.15 (more smoothing) | 826 | 369 | 860 | 374 | 866 | 376 | 6971 | -42 | ❌ REJECT | ❌ REJECT Δ-42. S-Curve: acc-49 sm+7 |
| P4-E9 | GP combo: kH=1.45 + betaSpeed=0.15 + betaPos=0.15 | 875 | 362 | 860 | 374 | 861 | 376 | 7008 | -5 | ❌ REJECT | ❌ REJECT Δ-5. Grand Prix: acc-5 sm+0 |
| P4-E10 | GP full smooth: maxSteerStep=0.06 + kH=1.45 + kPH=0.10 + steeringScale=0.50 | 875 | 362 | 860 | 374 | 863 | 378 | 7012 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc-3 sm+2 |
| P4-F1 | F-ish bypass tight: detourPathBlend=0.25 + safetyMargin=0.38 + rejoinTicks=15 | 875 | 362 | 858 | 372 | 866 | 376 | 7009 | -4 | ❌ REJECT | ❌ REJECT Δ-4. Figure-ish: acc-2 sm-2 |
| P4-F2 | F-ish bypass fast: Ndetect=2 + vObsSafe=2.0 + rejoinCTThresh=0.4 | 875 | 362 | 860 | 372 | 866 | 376 | 7011 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc+0 sm-2 |
| P4-F3 | F-ish bypass tight+fast combo: detourPathBlend=0.25 + Ndetect=2 + rejoinTicks=15 + vObsSafe=2.0 | 875 | 362 | 862 | 372 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. Figure-ish: acc+2 sm-2 |
| P4-F4 | F-ish bypass max tight: detourPathBlend=0.30 + rejoinTicks=12 (push limits) | 875 | 362 | 858 | 374 | 866 | 376 | 6411 | -602 | ❌ REJECT | ❌ REJECT Δ-602. Figure-ish: acc-2 sm+0 |
| P4-F5 | F-ish bypass geometry: maxDetourFromProj 2.2→1.8 (tighter detour reach) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-F6 | F-ish bypass geometry: maxLateralFromPath 1.7→1.6 (narrower lateral — risky) | 875 | 362 | 859 | 373 | 866 | 376 | 7011 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc-1 sm-1 |
| P4-F7 | GP bypass tight: detourPathBlend=0.25 + safetyMargin=0.38 + rejoinTicks=15 | 875 | 362 | 860 | 374 | 864 | 375 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-2 sm-1 |
| P4-F8 | GP bypass fast: Ndetect=2 + vObsSafe=2.0 + rejoinCTThresh=0.4 | 875 | 362 | 860 | 374 | 865 | 375 | 7011 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Grand Prix: acc-1 sm-1 |
| P4-F9 | GP bypass tight+fast combo: detourPathBlend=0.25 + Ndetect=2 + rejoinTicks=15 + vObsSafe=2.0 | 875 | 362 | 860 | 374 | 864 | 375 | 7010 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-2 sm-1 |
| P4-F10 | GP bypass geometry: maxDetourFromProj 2.2→1.8 (tighter detour reach on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-F11 | GP bypass geometry: maxLateralFromPath 1.7→1.6 (narrower lateral on GP — risky) | 875 | 362 | 860 | 374 | 866 | 375 | 7012 | -1 | ❌ REJECT | ❌ REJECT Δ-1. Grand Prix: acc+0 sm-1 |
| P4-F12 | F-ish bypassAngleMaxDeg 70→80 (wider arc window on bowtie) | 875 | 362 | 859 | 373 | 866 | 376 | 7011 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc-1 sm-1 |
| P4-F13 | GP bypassAngleMaxDeg 70→80 (wider arc window on GP) | 875 | 362 | 860 | 374 | 866 | 376 | 7013 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-F14 | F-ish bypassMinScale 0.75→0.65 (tighter inner aim on bowtie bypass) | 875 | 362 | 861 | 374 | 866 | 376 | 7014 | +1 | ✅ KEEP | ✅ KEEP Δ+1. no component change |
| P4-F15 | GP bypassMinScale 0.75→0.65 (tighter inner aim on GP bypass) | 875 | 362 | 861 | 374 | 866 | 376 | 7014 | +0 | ❌ REJECT | ❌ REJECT Δ+0. no component change |
| P4-F16 | F-ish full obstacle: detourPathBlend=0.25+rejoinTicks=15+Ndetect=2+vObsSafe=2.0+rejoinCTThresh=0.4 | 875 | 362 | 861 | 372 | 866 | 376 | 7012 | -2 | ❌ REJECT | ❌ REJECT Δ-2. Figure-ish: acc+0 sm-2 |
| P4-F17 | GP full obstacle: detourPathBlend=0.25+rejoinTicks=15+Ndetect=2+vObsSafe=2.0+rejoinCTThresh=0.4 | 875 | 362 | 861 | 374 | 864 | 375 | 7011 | -3 | ❌ REJECT | ❌ REJECT Δ-3. Grand Prix: acc-2 sm-1 |

> **Session ended:** 2026-04-07T03:34:51.344399
> **Final rollingBest:** 7014 (started 6954, gain +60)
> **Kept:** 14  |  **Tried:** 117  |  **Skipped:** 3
