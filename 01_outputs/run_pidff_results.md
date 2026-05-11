# PID+FF Experiment Results
> Started: 2026-04-15T22:14:01.877786
> Mode: SMOKE (5 experiments)
> rollingBest at start: 7040
> Experiments: 5

| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |
|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|
| PIDFF-S1 | F-ish kIH=0.05 (integral only, small — does it correct bowtie heading drift?) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| PIDFF-S2 | F-ish kFF=0.25 (feedforward only — does curvature preview improve curve tracking?) | 0 | 0 | 828 | 376 | 869 | 376 | 4649 | -2391 | ❌ REJECT(COLLISION) | Δ-2391. S-Curve: acc-878 sm-371; Figure-ish: acc-41 sm-1 |
| PIDFF-S3 | F-ish kIH=0.05+kFF=0.25 (combined conservative — best of both?) | 878 | 371 | 828 | 377 | 869 | 376 | 6999 | -41 | ❌ REJECT | Δ-41. Figure-ish: acc-41 sm+0 |
| PIDFF-S4 | GP kIH=0.05+kFF=0.25 (smoke on GP — same conservative combo) | 878 | 371 | 869 | 377 | 857 | 375 | 7027 | -13 | ❌ REJECT | Δ-13. Grand Prix: acc-12 sm-1 |
| PIDFF-S5 | S-Curve kIH=0.05+kFF=0.25 (smoke on S-Curve — same conservative combo) | 864 | 372 | 0 | 0 | 0 | 0 | 2336 | -4704 | ❌ REJECT(COLLISION) | Δ-4704. S-Curve: acc-14 sm+1; Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |

> **Session ended:** 2026-04-15T22:53:26.067528
> **Mode:** SMOKE (5 experiments)
> **Final rollingBest:** 7040 (gain +0 vs start 7040)
> **Kept:** 0  |  **Tried:** 5
> **S-Curve:**    acc=878 sm=371
> **Figure-ish:** acc=869 sm=377
> **Grand Prix:**  acc=869 sm=376
| PIDFF-S1 | F-ish kIH=0.05 (integral only, small — does it correct bowtie heading drift?) | 878 | 371 | 0 | 0 | 869 | 376 | 4694 | -2346 | ❌ REJECT(COLLISION) | Δ-2346. Figure-ish: acc-869 sm-377 |
| PIDFF-S2 | F-ish kFF=0.25 (feedforward only — does curvature preview improve curve tracking?) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| PIDFF-S1 | F-ish kIH=0.05 (integral only, small — does it correct bowtie heading drift?) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| PIDFF-S1 | F-ish kIH=0.05 (integral only, small — does it correct bowtie heading drift?) | 878 | 371 | 866 | 377 | 869 | 376 | 7037 | -3 | ✅ KEEP | Δ-3. no component change |
| PIDFF-S2 | F-ish kFF=0.25 (feedforward only — does curvature preview improve curve tracking?) | 878 | 371 | 828 | 377 | 869 | 376 | 6999 | -41 | ✅ KEEP | Δ-41. no component change |
| PIDFF-S1 | F-ish kIH=0.05 (integral only, small — does it correct bowtie heading drift?) | 878 | 371 | 866 | 377 | 869 | 376 | 7037 | +7037 | 🆕 NEW HIGH | Δ+7037. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-A1 | Group A: F-ish kIH=0.03 (very small integral — gentle correction of bowtie drift) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +7038 | 🆕 NEW HIGH | Δ+7038. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-S2 | F-ish kFF=0.25 (feedforward only — does curvature preview improve curve tracking?) | 878 | 371 | 828 | 377 | 869 | 376 | 6999 | -38 | ❌ REJECT | Δ-38. S-Curve: acc+878 sm+371; Figure-ish: acc-38 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-S1 | F-ish kIH=0.05 (integral only, small — does it correct bowtie heading drift?) | 0 | 0 | 866 | 377 | 869 | 376 | 4688 | +4688 | ❌ REJECT(COLLISION) | Δ+4688. Figure-ish: acc+866 sm+377; Grand Prix: acc+869 sm+376 |

> **Session ended:** 2026-04-16T00:14:21.659328
> **Mode:** SMOKE (5 experiments)
> **Final rollingBest:** 0 (gain +0 vs start 0)
> **Kept:** 0  |  **Tried:** 1
> **S-Curve:**    acc=0 sm=0
> **Figure-ish:** acc=0 sm=0
> **Grand Prix:**  acc=0 sm=0
| PIDFF-A1 | Group A: F-ish kIH=0.03 (very small integral — gentle correction of bowtie drift) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +7038 | 🆕 NEW HIGH | Δ+7038. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-A2 | Group A: F-ish kIH=0.05 (conservative — matches smoke winner; isolated A-series run) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4689 | ❌ REJECT(COLLISION) | Δ-4689. S-Curve: acc+878 sm+371; Figure-ish: acc-867 sm-377 |
| PIDFF-A1 | Group A: F-ish kIH=0.03 (very small integral — gentle correction of bowtie drift) | 878 | 371 | 867 | 377 | 0 | 0 | 4693 | +4693 | ❌ REJECT(COLLISION) | Δ+4693. S-Curve: acc+878 sm+371; Figure-ish: acc+867 sm+377 |
| PIDFF-A1 | Group A: F-ish kIH=0.03 (very small integral — gentle correction of bowtie drift) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | +2349 | ❌ REJECT(COLLISION) | Δ+2349. S-Curve: acc+878 sm+371 |
| PIDFF-A2 | Group A: F-ish kIH=0.05 (conservative — matches smoke winner; isolated A-series run) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-A3 | Group A: F-ish kIH=0.08 (moderate integral — stronger drift correction on bowtie) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-A4 | Group A: F-ish kIH=0.10 (strong integral — approaching anti-windup threshold) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-A5 | Group A: F-ish kIH=0.12 (aggressive — near anti-windup clamp kIHMax=0.15; watch oscillation) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-B1 | Group B: F-ish kFF=0.10 (small feedforward — light curvature preview on curves) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-B2 | Group B: F-ish kFF=0.20 (moderate feedforward — noticeable curvature pre-steer) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-B3 | Group B: F-ish kFF=0.30 (strong feedforward — aggressive curvature preview on bowtie) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-B4 | Group B: F-ish kFF=0.40 (very strong feedforward — does bowtie benefit or oscillate?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-B5 | Group B: F-ish kFF=0.50 (aggressive — upper limit test; watch overshoot on tight bowtie curves) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-C1 | Group C: F-ish ffLookaheadDist=5 (short horizon — local curvature; responsive but noisy) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-C2 | Group C: F-ish ffLookaheadDist=6 (slightly longer — smoother than 5 but still local) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-C3 | Group C: F-ish ffLookaheadDist=10 (long horizon — preview further ahead on bowtie) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-C4 | Group C: F-ish ffLookaheadDist=12 (very long — maximum curvature preview; does bowtie benefit?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-D1 | Group D: F-ish kH=1.15 (−8% from 1.25) + kIH=0.05 + kFF=0.25 (compensate added authority) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-D2 | Group D: F-ish kH=1.10 (−12%) + kIH=0.05 + kFF=0.25 (more kH reduction; does accuracy hold?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-D3 | Group D: F-ish kH=1.05 (−16%) + kIH=0.05 + kFF=0.25 (large reduction; FF+integral carry load) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-D4 | Group D: F-ish kH=1.00 (−20%) + kIH=0.05 + kFF=0.25 (aggressive — minimal proportional heading) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-E1 | Group E: F-ish kPH=0.05 + kIH=0.05 + kFF=0.25 (reduce path-heading; integral/FF compensate) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-E2 | Group E: F-ish kPH=0.04 + kIH=0.05 + kFF=0.25 (further reduction — does path tracking hold?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-E3 | Group E: F-ish kPH=0.03 + kIH=0.05 + kFF=0.25 (very low kPH — nearly all integral/FF for heading) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-F1 | Group F: GP kIH=0.05 (conservative integral on GP oval — does heading drift exist here?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-F2 | Group F: GP kIH=0.08 (moderate integral on GP — stronger drift correction) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-F3 | Group F: GP kIH=0.10 (strong integral on GP — approaching anti-windup; watch smoothness) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-G1 | Group G: GP kFF=0.15 (light feedforward on GP — wide curves benefit from preview?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-G2 | Group G: GP kFF=0.25 (moderate feedforward on GP — matches smoke combo value) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-G3 | Group G: GP kFF=0.35 (strong feedforward on GP — aggressive curvature pre-steer on oval) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-H1 | Group H: S-Curve kIH=0.05 (conservative integral on S-Curve — heading drift on tight bends?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-H2 | Group H: S-Curve kIH=0.08 (moderate integral on S-Curve — stronger correction on bends) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-I1 | Group I: S-Curve kFF=0.15 (light feedforward on S-bends — curvature preview on tight turns?) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-I2 | Group I: S-Curve kFF=0.25 (moderate feedforward on S-Curve — matches smoke winner value) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-J1 | Group J: F-ish kIH=0.05+kFF=0.25+ffLookaheadDist=8.0 (3-param: integral+FF+horizon) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-J2 | Group J: F-ish kIH=0.05+kFF=0.25+kH=1.15 (3-param: integral+FF+reduced kH) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-J3 | Group J: F-ish kIH=0.05+kFF=0.25+kPH=0.05 (3-param: integral+FF+reduced kPH) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-J4 | Group J: F-ish kIH=0.05+kFF=0.25+ffLookaheadDist=8.0+kH=1.15 (all-best 4-param on F-ish) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-J5 | Group J: F-ish kIH=0.05+kFF=0.25+kH=1.00 (all-best + kH−20% — maximum authority redistribution) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| PIDFF-K1 | Group K: GP kIH=0.05+kFF=0.25 (GP best integral+FF combined — port from F-ish smoke) | 878 | 371 | 869 | 377 | 857 | 375 | 7027 | +7027 | 🆕 NEW HIGH | Δ+7027. S-Curve: acc+878 sm+371; Figure-ish: acc+869 sm+377 |
| PIDFF-K2 | Group K: GP kIH=0.05+kFF=0.25+kH=1.35 (combo + kH −7% from 1.45 — compensate authority) | 878 | 371 | 869 | 377 | 854 | 377 | 7026 | -1 | ❌ REJECT | Δ-1. S-Curve: acc+878 sm+371; Figure-ish: acc+869 sm+377; Grand Prix: acc-3 sm+2 |
| PIDFF-A1 | Group A: F-ish kIH=0.03 (very small integral — gentle correction of bowtie drift) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +7038 | 🆕 NEW HIGH | Δ+7038. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-A2 | Group A: F-ish kIH=0.05 (conservative — matches smoke winner; isolated A-series run) | 878 | 371 | 866 | 377 | 869 | 376 | 7037 | -1 | ❌ REJECT | Δ-1. S-Curve: acc+878 sm+371; Figure-ish: acc-1 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-A3 | Group A: F-ish kIH=0.08 (moderate integral — stronger drift correction on bowtie) | 878 | 371 | 864 | 377 | 869 | 376 | 7035 | -3 | ❌ REJECT | Δ-3. S-Curve: acc+878 sm+371; Figure-ish: acc-3 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-A4 | Group A: F-ish kIH=0.10 (strong integral — approaching anti-windup threshold) | 878 | 371 | 864 | 377 | 869 | 376 | 7035 | -3 | ❌ REJECT | Δ-3. S-Curve: acc+878 sm+371; Figure-ish: acc-3 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-A5 | Group A: F-ish kIH=0.12 (aggressive — near anti-windup clamp kIHMax=0.15; watch oscillation) | 878 | 371 | 863 | 377 | 869 | 376 | 7034 | -4 | ❌ REJECT | Δ-4. S-Curve: acc+878 sm+371; Figure-ish: acc-4 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-B1 | Group B: F-ish kFF=0.10 (small feedforward — light curvature preview on curves) | 878 | 371 | 856 | 377 | 869 | 376 | 7027 | -11 | ❌ REJECT | Δ-11. S-Curve: acc+878 sm+371; Figure-ish: acc-11 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-B2 | Group B: F-ish kFF=0.20 (moderate feedforward — noticeable curvature pre-steer) | 878 | 371 | 837 | 377 | 869 | 376 | 7008 | -30 | ❌ REJECT | Δ-30. S-Curve: acc+878 sm+371; Figure-ish: acc-30 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-B3 | Group B: F-ish kFF=0.30 (strong feedforward — aggressive curvature preview on bowtie) | 878 | 371 | 818 | 377 | 869 | 376 | 6989 | -49 | ❌ REJECT | Δ-49. S-Curve: acc+878 sm+371; Figure-ish: acc-49 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-B4 | Group B: F-ish kFF=0.40 (very strong feedforward — does bowtie benefit or oscillate?) | 878 | 371 | 798 | 377 | 869 | 376 | 6969 | -69 | ❌ REJECT | Δ-69. S-Curve: acc+878 sm+371; Figure-ish: acc-69 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-B5 | Group B: F-ish kFF=0.50 (aggressive — upper limit test; watch overshoot on tight bowtie curves) | 878 | 371 | 781 | 376 | 869 | 376 | 6951 | -87 | ❌ REJECT | Δ-87. S-Curve: acc+878 sm+371; Figure-ish: acc-86 sm-1; Grand Prix: acc+869 sm+376 |
| PIDFF-C1 | Group C: F-ish ffLookaheadDist=5 (short horizon — local curvature; responsive but noisy) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +0 | ✅ KEEP | Δ+0. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-C2 | Group C: F-ish ffLookaheadDist=6 (slightly longer — smoother than 5 but still local) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +0 | ✅ KEEP | Δ+0. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-C3 | Group C: F-ish ffLookaheadDist=10 (long horizon — preview further ahead on bowtie) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +0 | ✅ KEEP | Δ+0. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-C4 | Group C: F-ish ffLookaheadDist=12 (very long — maximum curvature preview; does bowtie benefit?) | 878 | 371 | 867 | 377 | 869 | 376 | 7038 | +0 | ✅ KEEP | Δ+0. S-Curve: acc+878 sm+371; Grand Prix: acc+869 sm+376 |
| PIDFF-D1 | Group D: F-ish kH=1.15 (−8% from 1.25) + kIH=0.05 + kFF=0.25 (compensate added authority) | 878 | 371 | 823 | 378 | 869 | 376 | 6995 | -43 | ❌ REJECT | Δ-43. S-Curve: acc+878 sm+371; Figure-ish: acc-44 sm+1; Grand Prix: acc+869 sm+376 |
| PIDFF-D2 | Group D: F-ish kH=1.10 (−12%) + kIH=0.05 + kFF=0.25 (more kH reduction; does accuracy hold?) | 878 | 371 | 819 | 379 | 869 | 376 | 6992 | -46 | ❌ REJECT | Δ-46. S-Curve: acc+878 sm+371; Figure-ish: acc-48 sm+2; Grand Prix: acc+869 sm+376 |
| PIDFF-D3 | Group D: F-ish kH=1.05 (−16%) + kIH=0.05 + kFF=0.25 (large reduction; FF+integral carry load) | 878 | 371 | 813 | 379 | 869 | 376 | 6986 | -52 | ❌ REJECT | Δ-52. S-Curve: acc+878 sm+371; Figure-ish: acc-54 sm+2; Grand Prix: acc+869 sm+376 |
| PIDFF-D4 | Group D: F-ish kH=1.00 (−20%) + kIH=0.05 + kFF=0.25 (aggressive — minimal proportional heading) | 878 | 371 | 807 | 381 | 869 | 376 | 6982 | -56 | ❌ REJECT | Δ-56. S-Curve: acc+878 sm+371; Figure-ish: acc-60 sm+4; Grand Prix: acc+869 sm+376 |
| PIDFF-E1 | Group E: F-ish kPH=0.05 + kIH=0.05 + kFF=0.25 (reduce path-heading; integral/FF compensate) | 878 | 371 | 830 | 377 | 869 | 376 | 7001 | -37 | ❌ REJECT | Δ-37. S-Curve: acc+878 sm+371; Figure-ish: acc-37 sm+0; Grand Prix: acc+869 sm+376 |
| PIDFF-A1 | kIH=0.02 all tracks — just below Fish known best; SC/GP starting low | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-A2 | kIH=0.03 all tracks — Fish confirmed best; SC/GP: does this value work? | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-A3 | kIH=0.05 all tracks — moderate integral; above Fish best but test SC/GP | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-A4 | kIH=0.08 all tracks — strong integral; SC/GP may benefit more | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-A5 | kIH=0.10 all tracks — aggressive integral; approaching anti-windup | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-A6 | kIH=0.12 all tracks — near anti-windup clamp 0.15; upper bracket | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-B1 | kFF sweep 1 — SC=0.10, GP=0.05 (light feedforward, Fish unchanged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-B2 | kFF sweep 2 — SC=0.20, GP=0.10 (moderate feedforward) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-B3 | kFF sweep 3 — SC=0.30, GP=0.20 (strong feedforward on SC, moderate GP) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-B4 | kFF sweep 4 — SC=0.40, GP=0.30 (aggressive SC feedforward, upper test) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-C1 | Combo kIH+kFF — SC: best kIH + kFF=0.20; GP: best kIH + kFF=0.10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-C2 | Combo kIH+kFF+kH reduction — SC kH=1.50, GP kH=1.35 (compensate added authority) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-D1 | Asymmetric kIH — SC=0.08, Fish=0.03, GP=0.05 (track-specific tuning) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| PIDFF-A1 | kIH=0.02 all tracks — just below Fish known best; SC/GP starting low | 876 | 369 | 867 | 377 | 868 | 375 | 7032 | +7032 | ✅ KEEP [S-Curve, Figure-ish, Grand Prix] | Δ+7032. no component change |
| PIDFF-A2 | kIH=0.03 all tracks — Fish confirmed best; SC/GP: does this value work? | 875 | 369 | 867 | 377 | 868 | 376 | 7032 | +0 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+0. S-Curve: acc-1 sm+0; Grand Prix: acc+0 sm+1 |
| PIDFF-A3 | kIH=0.05 all tracks — moderate integral; above Fish best but test SC/GP | 874 | 370 | 866 | 377 | 867 | 375 | 7029 | -3 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-3. S-Curve: acc-2 sm+1; Figure-ish: acc-1 sm+0; Grand Prix: acc-1 sm+0 |
| PIDFF-A4 | kIH=0.08 all tracks — strong integral; SC/GP may benefit more | 872 | 370 | 864 | 377 | 867 | 375 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-7. S-Curve: acc-4 sm+1; Figure-ish: acc-3 sm+0; Grand Prix: acc-1 sm+0 |
| PIDFF-A5 | kIH=0.10 all tracks — aggressive integral; approaching anti-windup | 871 | 368 | 864 | 377 | 866 | 375 | 7021 | -11 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-11. S-Curve: acc-5 sm-1; Figure-ish: acc-3 sm+0; Grand Prix: acc-2 sm+0 |
| PIDFF-A6 | kIH=0.12 all tracks — near anti-windup clamp 0.15; upper bracket | 870 | 368 | 863 | 377 | 865 | 375 | 7018 | -14 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-14. S-Curve: acc-6 sm-1; Figure-ish: acc-4 sm+0; Grand Prix: acc-3 sm+0 |
| PIDFF-B1 | kFF sweep 1 — SC=0.10, GP=0.05 (light feedforward, Fish unchanged) | 871 | 371 | 867 | 377 | 867 | 375 | 7028 | -4 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-4. S-Curve: acc-5 sm+2; Grand Prix: acc-1 sm+0 |
| PIDFF-B2 | kFF sweep 2 — SC=0.20, GP=0.10 (moderate feedforward) | 868 | 372 | 867 | 377 | 865 | 376 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-7. S-Curve: acc-8 sm+3; Grand Prix: acc-3 sm+1 |
| PIDFF-A1 | kIH=0.02 all tracks — just below Fish known best; SC/GP starting low | 876 | 369 | 867 | 377 | 868 | 375 | 7032 | +7032 | ✅ KEEP [S-Curve, Figure-ish, Grand Prix] | Δ+7032. no component change |
| PIDFF-A2 | kIH=0.03 all tracks — Fish confirmed best; SC/GP: does this value work? | 875 | 369 | 867 | 377 | 868 | 376 | 7032 | +0 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+0. S-Curve: acc-1 sm+0; Grand Prix: acc+0 sm+1 |
| PIDFF-A3 | kIH=0.05 all tracks — moderate integral; above Fish best but test SC/GP | 874 | 370 | 866 | 377 | 867 | 375 | 7029 | -3 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-3. S-Curve: acc-2 sm+1; Figure-ish: acc-1 sm+0; Grand Prix: acc-1 sm+0 |
| PIDFF-A4 | kIH=0.08 all tracks — strong integral; SC/GP may benefit more | 872 | 370 | 864 | 377 | 867 | 375 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-7. S-Curve: acc-4 sm+1; Figure-ish: acc-3 sm+0; Grand Prix: acc-1 sm+0 |
| PIDFF-A5 | kIH=0.10 all tracks — aggressive integral; approaching anti-windup | 871 | 368 | 864 | 377 | 866 | 375 | 7021 | -11 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-11. S-Curve: acc-5 sm-1; Figure-ish: acc-3 sm+0; Grand Prix: acc-2 sm+0 |
| PIDFF-A6 | kIH=0.12 all tracks — near anti-windup clamp 0.15; upper bracket | 870 | 368 | 863 | 377 | 865 | 375 | 7018 | -14 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-14. S-Curve: acc-6 sm-1; Figure-ish: acc-4 sm+0; Grand Prix: acc-3 sm+0 |
| PIDFF-B1 | kFF sweep 1 — SC=0.10, GP=0.05 (light feedforward, Fish unchanged) | 871 | 371 | 867 | 377 | 867 | 375 | 7028 | -4 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-4. S-Curve: acc-5 sm+2; Grand Prix: acc-1 sm+0 |
| PIDFF-B2 | kFF sweep 2 — SC=0.20, GP=0.10 (moderate feedforward) | 868 | 372 | 867 | 377 | 865 | 376 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-7. S-Curve: acc-8 sm+3; Grand Prix: acc-3 sm+1 |
| PIDFF-B3 | kFF sweep 3 — SC=0.30, GP=0.20 (strong feedforward on SC, moderate GP) | 865 | 372 | 867 | 377 | 859 | 375 | 7015 | -17 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-17. S-Curve: acc-11 sm+3; Grand Prix: acc-9 sm+0 |
| PIDFF-B4 | kFF sweep 4 — SC=0.40, GP=0.30 (aggressive SC feedforward, upper test) | 862 | 369 | 867 | 377 | 854 | 375 | 7004 | -28 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-28. S-Curve: acc-14 sm+0; Grand Prix: acc-14 sm+0 |
| PIDFF-C1 | Combo kIH+kFF — SC: best kIH + kFF=0.20; GP: best kIH + kFF=0.10 | 868 | 372 | 867 | 377 | 865 | 376 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-7. S-Curve: acc-8 sm+3; Grand Prix: acc-3 sm+1 |
| PIDFF-C2 | Combo kIH+kFF+kH reduction — SC kH=1.50, GP kH=1.35 (compensate added authority) | 868 | 373 | 867 | 377 | 863 | 377 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-7. S-Curve: acc-8 sm+4; Grand Prix: acc-5 sm+2 |
| PIDFF-D1 | Asymmetric kIH — SC=0.08, Fish=0.03, GP=0.05 (track-specific tuning) | 872 | 370 | 867 | 377 | 867 | 375 | 7028 | -4 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-4. S-Curve: acc-4 sm+1; Grand Prix: acc-1 sm+0 |
| PIDFF-D2 | Asymmetric kIH — SC=0.10, Fish=0.03, GP=0.08 (SC/GP push higher) | 871 | 368 | 867 | 377 | 867 | 375 | 7025 | -7 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-7. S-Curve: acc-5 sm-1; Grand Prix: acc-1 sm+0 |
| PIDFF-D3 | Asymmetric kIH — SC=0.05, Fish=0.02, GP=0.03 (lower end bracket) | 874 | 370 | 867 | 377 | 868 | 376 | 7032 | +0 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+0. S-Curve: acc-2 sm+1; Grand Prix: acc+0 sm+1 |
| PIDFF-D4 | All-best combo — each track: best kIH + best kFF stacked | 864 | 370 | 867 | 377 | 864 | 375 | 7017 | -15 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-15. S-Curve: acc-12 sm+1; Grand Prix: acc-4 sm+0 |

> **Session ended:** 2026-04-16T15:46:08.143876
> **Mode:** FULL (16 experiments)
> **Final rollingBest:** 7032 (gain +7032 vs start 0)
> **Kept:** 1  |  **Tried:** 16
> **S-Curve:**    acc=876 sm=369
> **Figure-ish:** acc=867 sm=377
> **Grand Prix:**  acc=868 sm=375
| PIDFF-E1 | maxSteerStep reduce — SC=0.05 Fish=0.05 GP=0.05 (one step smoother all tracks) | 875 | 374 | 850 | 380 | 858 | 380 | 7017 | -15 | ✅ KEEP [S-Curve] | Δ-15. Figure-ish: acc-17 sm+3; Grand Prix: acc-10 sm+5 |
| PIDFF-E2 | maxSteerStep reduce — SC=0.04 Fish=0.04 GP=0.04 (two steps smoother) | 825 | 375 | 767 | 357 | 826 | 382 | 6832 | -185 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-185. S-Curve: acc-50 sm+1; Figure-ish: acc-100 sm-20; Grand Prix: acc-42 sm+7 |
| PIDFF-E3 | maxSteerStep asymmetric — SC=0.05 Fish=0.04 GP=0.05 (Fish tightest curves gets most smoothing) | 875 | 374 | 767 | 357 | 858 | 380 | 6911 | -106 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-106. Figure-ish: acc-100 sm-20; Grand Prix: acc-10 sm+5 |
| PIDFF-F1 | throttleAlpha up — SC=0.80 Fish=0.70 GP=0.70 | 875 | 373 | 868 | 377 | 869 | 376 | 7038 | +21 | ✅ KEEP [Figure-ish, Grand Prix] | Δ+21. S-Curve: acc+0 sm-1 |
| PIDFF-F2 | throttleAlpha up — SC=0.85 Fish=0.75 GP=0.75 | 875 | 373 | 867 | 377 | 869 | 376 | 7037 | -1 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-1. S-Curve: acc+0 sm-1; Figure-ish: acc-1 sm+0 |
| PIDFF-F3 | throttleAlpha up — SC=0.90 Fish=0.80 GP=0.80 (strong smoothing) | 875 | 373 | 867 | 377 | 869 | 376 | 7037 | -1 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-1. S-Curve: acc+0 sm-1; Figure-ish: acc-1 sm+0 |
| PIDFF-G1 | kFF low — SC=0.15 Fish=0.10 GP=0.15 (light pre-steering before curves) | 871 | 372 | 855 | 377 | 863 | 376 | 7014 | -24 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-24. S-Curve: acc-4 sm-2; Figure-ish: acc-13 sm+0; Grand Prix: acc-6 sm+0 |
| PIDFF-G2 | kFF medium — SC=0.25 Fish=0.15 GP=0.25 | 868 | 372 | 846 | 377 | 857 | 376 | 6996 | -42 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-42. S-Curve: acc-7 sm-2; Figure-ish: acc-22 sm+0; Grand Prix: acc-12 sm+0 |
| PIDFF-G3 | kFF high — SC=0.35 Fish=0.20 GP=0.30 | 865 | 373 | 837 | 377 | 854 | 375 | 6981 | -57 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-57. S-Curve: acc-10 sm-1; Figure-ish: acc-31 sm+0; Grand Prix: acc-15 sm-1 |
| PIDFF-H1 | kH fine — SC=1.65 Fish=1.20 GP=1.40 | 871 | 371 | 867 | 378 | 868 | 376 | 7031 | -7 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-7. S-Curve: acc-4 sm-3; Figure-ish: acc-1 sm+1; Grand Prix: acc-1 sm+0 |
| PIDFF-H2 | kH fine — SC=1.55 Fish=1.30 GP=1.50 | 878 | 374 | 869 | 376 | 869 | 375 | 7041 | +3 | ✅ KEEP [S-Curve] | Δ+3. Figure-ish: acc+1 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-H3 | kH fine — SC=1.70 Fish=1.15 GP=1.35 | 867 | 360 | 864 | 378 | 866 | 376 | 7011 | -30 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-30. S-Curve: acc-11 sm-14; Figure-ish: acc-4 sm+1; Grand Prix: acc-3 sm+0 |
| PIDFF-I1 | kCT reduce SC/GP — SC=0.50 GP=0.45 | 878 | 372 | 868 | 377 | 868 | 375 | 7038 | -3 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-3. S-Curve: acc+0 sm-2; Grand Prix: acc-1 sm-1 |
| PIDFF-I2 | kCT tune — SC=0.55 GP=0.50 (match Fish) | 878 | 374 | 868 | 377 | 868 | 375 | 7040 | -1 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-1. Grand Prix: acc-1 sm-1 |
| PIDFF-I3 | kCT stronger — SC=0.70 GP=0.65 | 876 | 373 | 868 | 377 | 869 | 376 | 7039 | -2 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-2. S-Curve: acc-2 sm-1 |
| PIDFF-J1 | Smooth combo — SC: step=0.05/alpha=0.80/kFF=0.20 | Fish: step=0.05/alpha=0.70/kFF=0.10 | GP: step=0.05/alpha=0.75/kFF=0.20 | 870 | 373 | 847 | 380 | 853 | 379 | 7002 | -39 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-39. S-Curve: acc-8 sm-1; Figure-ish: acc-21 sm+3; Grand Prix: acc-16 sm+3 |
| PIDFF-J2 | Smooth combo aggressive — SC: step=0.04/alpha=0.85/kFF=0.25 | Fish: step=0.04/alpha=0.75/kFF=0.15 | GP: step=0.04/alpha=0.80/kFF=0.25 | 869 | 367 | 728 | 350 | 827 | 381 | 6822 | -219 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-219. S-Curve: acc-9 sm-7; Figure-ish: acc-140 sm-27; Grand Prix: acc-42 sm+5 |

> **Session ended:** 2026-04-16T16:50:21.539602
> **Mode:** FULL (17 experiments)
> **Final rollingBest:** 7041 (gain +9 vs start 7032)
> **Kept:** 3  |  **Tried:** 17
> **S-Curve:**    acc=878 sm=374
> **Figure-ish:** acc=868 sm=377
> **Grand Prix:**  acc=869 sm=376
| PIDFF-K1 | kPH lower — SC=0.12 Fish=0.05 GP=0.04 (less heading damping, faster correction) | 879 | 372 | 868 | 377 | 869 | 376 | 7041 | +0 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+0. S-Curve: acc+1 sm-2 |
| PIDFF-K2 | kPH higher — SC=0.18 Fish=0.07 GP=0.06 (more damping, less oscillation) | 878 | 372 | 868 | 377 | 868 | 375 | 7038 | -3 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-3. S-Curve: acc+0 sm-2; Grand Prix: acc-1 sm-1 |
| PIDFF-K3 | kPH wider bracket — SC=0.20 Fish=0.08 GP=0.07 | 878 | 372 | 868 | 377 | 868 | 375 | 7038 | -3 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-3. S-Curve: acc+0 sm-2; Grand Prix: acc-1 sm-1 |
| PIDFF-L1 | kTurnSlow down — SC=0.50 Fish=0.55 GP=0.50 (slightly faster in corners) | 874 | 370 | 867 | 377 | 869 | 376 | 7033 | -8 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-8. S-Curve: acc-4 sm-4; Figure-ish: acc-1 sm+0 |
| PIDFF-L2 | kTurnSlow up — SC=0.60 Fish=0.65 GP=0.55 (more slowdown at corners = better acc) | 876 | 371 | 867 | 377 | 869 | 375 | 7035 | -6 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-6. S-Curve: acc-2 sm-3; Figure-ish: acc-1 sm+0; Grand Prix: acc+0 sm-1 |
| PIDFF-L3 | kTurnSlow higher — SC=0.65 Fish=0.70 GP=0.60 | 877 | 372 | 864 | 378 | 867 | 375 | 7033 | -8 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-8. S-Curve: acc-1 sm-2; Figure-ish: acc-4 sm+1; Grand Prix: acc-2 sm-1 |
| PIDFF-M1 | betaHeading lower — SC=0.20 GP=0.20 (more cross-track, less heading) | 874 | 373 | 868 | 377 | 864 | 375 | 7031 | -10 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-10. S-Curve: acc-4 sm-1; Grand Prix: acc-5 sm-1 |
| PIDFF-M2 | betaHeading higher — SC=0.30 GP=0.30 (more heading influence) | 877 | 371 | 868 | 377 | 870 | 375 | 7038 | -3 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-3. S-Curve: acc-1 sm-3; Grand Prix: acc+1 sm-1 |
| PIDFF-M3 | betaSpeed Fish — Fish=0.12 (slightly more speed influence on Fish correction) | 878 | 373 | 868 | 377 | 869 | 376 | 7041 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. S-Curve: acc+0 sm-1 |
| PIDFF-N1 | steeringScale — Fish=0.55 GP=0.48 (slightly lower authority) | 878 | 373 | 862 | 379 | 868 | 376 | 7036 | -5 | ❌ REJECT ALL (Figure-ish, Grand Prix) | Δ-5. S-Curve: acc+0 sm-1; Figure-ish: acc-6 sm+2; Grand Prix: acc-1 sm+0 |
| PIDFF-N2 | steeringScale — Fish=0.60 GP=0.52 (higher authority) | 878 | 373 | 868 | 378 | 869 | 375 | 7041 | +0 | ✅ KEEP [Figure-ish] | Δ+0. S-Curve: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-O1 | Combo kPH+kTurnSlow — SC: kPH=0.18/kTurnSlow=0.60 | Fish: kPH=0.07/kTurnSlow=0.65 | GP: kPH=0.06/kTurnSlow=0.55 | 876 | 372 | 866 | 377 | 868 | 375 | 7034 | -7 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-7. S-Curve: acc-2 sm-2; Figure-ish: acc-2 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-O2 | Full combo — kPH+kTurnSlow+betaHeading best per track | 878 | 370 | 864 | 377 | 868 | 374 | 7031 | -10 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-10. S-Curve: acc+0 sm-4; Figure-ish: acc-4 sm-1; Grand Prix: acc-1 sm-2 |

> **Session ended:** 2026-04-16T17:07:13.512432
> **Mode:** FULL (30 experiments)
> **Final rollingBest:** 7041 (gain +0 vs start 7041)
> **Kept:** 1  |  **Tried:** 30
> **S-Curve:**    acc=878 sm=374
> **Figure-ish:** acc=868 sm=378
> **Grand Prix:**  acc=869 sm=376
| PIDFF-P1 | lookaheadScale — SC=0.90 Fish=0.90 GP=0.90 (all more reactive) | 883 | 372 | 859 | 376 | 866 | 376 | 7032 | -9 | ✅ KEEP [S-Curve] | Δ-9. Figure-ish: acc-9 sm-2; Grand Prix: acc-3 sm+0 |
| PIDFF-P2 | lookaheadScale — SC=0.85 Fish=0.85 GP=0.85 (very reactive) | 885 | 371 | 851 | 377 | 864 | 375 | 7023 | -9 | ✅ KEEP [S-Curve] | Δ-9. Figure-ish: acc-17 sm-1; Grand Prix: acc-5 sm-1 |
| PIDFF-P3 | lookaheadScale asymmetric — SC=0.90 Fish=0.85 GP=0.90 (Fish tightest) | 883 | 372 | 851 | 377 | 866 | 376 | 7025 | +2 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+2. S-Curve: acc-2 sm+1; Figure-ish: acc-17 sm-1; Grand Prix: acc-3 sm+0 |
| PIDFF-P4 | lookaheadScale aggressive — SC=0.80 Fish=0.80 GP=0.80 (very close focus) | 885 | 372 | 837 | 376 | 861 | 375 | 7006 | -17 | ✅ KEEP [S-Curve] | Δ-17. Figure-ish: acc-31 sm-2; Grand Prix: acc-8 sm-1 |
| PIDFF-Q1 | Fish vMaxCap down — Fish=5.50 (from 6.0, more precise at bowtie) | 885 | 372 | 865 | 376 | 869 | 376 | 7043 | +37 | ❌ REJECT ALL (Figure-ish) | Δ+37. Figure-ish: acc-3 sm-2 |
| PIDFF-Q2 | Fish vMaxCap down — Fish=5.00 (match SC speed profile) | 885 | 372 | 865 | 376 | 869 | 376 | 7043 | +37 | ❌ REJECT ALL (Figure-ish) | Δ+37. Figure-ish: acc-3 sm-2 |
| PIDFF-Q3 | Fish vMaxCap down — Fish=4.50 (aggressive slowdown) | 885 | 372 | 865 | 376 | 869 | 376 | 7043 | +37 | ❌ REJECT ALL (Figure-ish) | Δ+37. Figure-ish: acc-3 sm-2 |
| PIDFF-R1 | GP throttleAlpha — GP=0.70 (from 0.60 default, smoother speed profile) | 885 | 372 | 868 | 377 | 869 | 376 | 7047 | +41 | ❌ REJECT ALL (Grand Prix) | Δ+41. Figure-ish: acc+0 sm-1 |
| PIDFF-R2 | GP throttleAlpha — GP=0.75 (match SC level) | 885 | 372 | 868 | 377 | 869 | 376 | 7047 | +41 | ❌ REJECT ALL (Grand Prix) | Δ+41. Figure-ish: acc+0 sm-1 |
| PIDFF-R3 | Fish betaHeading — Fish=0.25 (from 0.30 default, less heading filtering) | 885 | 372 | 864 | 377 | 869 | 376 | 7043 | +37 | ❌ REJECT ALL (Figure-ish) | Δ+37. Figure-ish: acc-4 sm-1 |
| PIDFF-R4 | Fish+GP kV — Fish=1.00 GP=1.00 (from 0.90 default, more velocity authority) | 885 | 372 | 868 | 377 | 868 | 376 | 7046 | +40 | ❌ REJECT ALL (Figure-ish, Grand Prix) | Δ+40. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm+0 |
| PIDFF-S3 | Combo lookahead+Fish vMaxCap — SC: la=0.90 | Fish: la=0.85/vMax=5.5 | GP: la=0.90/alpha=0.70 | 883 | 372 | 857 | 377 | 866 | 375 | 7030 | +24 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+24. S-Curve: acc-2 sm+0; Figure-ish: acc-11 sm-1; Grand Prix: acc-3 sm-1 |
| PIDFF-S4 | Full best combo — all untested defaults fixed per track | 883 | 372 | 858 | 376 | 867 | 375 | 7031 | +25 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+25. S-Curve: acc-2 sm+0; Figure-ish: acc-10 sm-2; Grand Prix: acc-2 sm-1 |

> **Session ended:** 2026-04-16T17:33:35.581350
> **Mode:** FULL (43 experiments)
> **Final rollingBest:** 7006 (gain -35 vs start 7041)
> **Kept:** 3  |  **Tried:** 43
> **S-Curve:**    acc=885 sm=372
> **Figure-ish:** acc=868 sm=378
> **Grand Prix:**  acc=869 sm=376
| PIDFF-T1 | SC kH=1.50 — slightly less heading gain with la=0.80 (reduce oscillation) | 885 | 373 | 868 | 378 | 869 | 376 | 7049 | +8 | ✅ KEEP [S-Curve] | Δ+8. no component change |
| PIDFF-T2 | SC kH=1.60 — more heading gain (more aggressive correction) | 885 | 371 | 868 | 378 | 869 | 376 | 7047 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2 |
| PIDFF-T3 | SC betaHeading=0.30 — more heading blend (recover lost smooth pts) | 887 | 371 | 868 | 378 | 869 | 376 | 7049 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. S-Curve: acc+2 sm-2 |
| PIDFF-T4 | SC la=0.75 — push lookahead even lower (can we get 887+ acc?) | 884 | 372 | 868 | 378 | 869 | 376 | 7047 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1 |
| PIDFF-T5 | SC kTurnSlow=0.60 (from 0.55) — slower in turns for better acc | 885 | 369 | 868 | 378 | 869 | 376 | 7045 | -4 | ❌ REJECT ALL (S-Curve) | Δ-4. S-Curve: acc+0 sm-4 |
| PIDFF-U1 | GP la=0.90 (from 0.95) — solo GP lookahead test | 885 | 373 | 868 | 378 | 866 | 376 | 7046 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Grand Prix: acc-3 sm+0 |
| PIDFF-U2 | GP kH=1.50 (from 1.45) — more heading gain | 885 | 373 | 868 | 378 | 869 | 375 | 7048 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc+0 sm-1 |
| PIDFF-U3 | GP kH=1.40 (from 1.45) — less heading gain | 885 | 373 | 868 | 378 | 868 | 376 | 7048 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc-1 sm+0 |
| PIDFF-U4 | GP kCT=0.50 (from 0.60 default) — less cross-track correction | 885 | 373 | 868 | 378 | 868 | 375 | 7047 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc-1 sm-1 |
| PIDFF-U5 | GP throttleAlpha=0.70 alone — smooth speed profile for GP | 885 | 373 | 868 | 378 | 869 | 376 | 7049 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. no component change |
| PIDFF-V1 | Fish vMaxCap=5.50 — re-test with correct base (steeringScale=0.60 restored) | 885 | 373 | 864 | 377 | 869 | 376 | 7044 | -5 | ❌ REJECT ALL (Figure-ish) | Δ-5. Figure-ish: acc-4 sm-1 |
| PIDFF-V2 | Fish vMaxCap=5.00 — re-test with correct base | 885 | 373 | 864 | 376 | 869 | 376 | 7043 | -6 | ❌ REJECT ALL (Figure-ish) | Δ-6. Figure-ish: acc-4 sm-2 |
| PIDFF-V3 | Fish lookaheadScale=1.05 — try MORE lookahead (not less) for bowtie | 885 | 373 | 870 | 378 | 869 | 376 | 7051 | +2 | ✅ KEEP [Figure-ish] | Δ+2. no component change |
| PIDFF-V4 | Fish lookaheadScale=1.10 — even more lookahead | 885 | 373 | 868 | 378 | 869 | 376 | 7049 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-2 sm+0 |
| PIDFF-V5 | Fish kH=1.15 (from 1.25) — less heading gain at bowtie | 885 | 373 | 865 | 379 | 869 | 376 | 7047 | -4 | ❌ REJECT ALL (Figure-ish) | Δ-4. Figure-ish: acc-5 sm+1 |
| PIDFF-V6 | Fish kH=1.35 (from 1.25) — more heading gain | 885 | 373 | 870 | 377 | 869 | 376 | 7050 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc+0 sm-1 |
| PIDFF-V7 | Fish alphaOffset=-0.10 (from default -0.08) — align with SC/GP | 885 | 373 | 869 | 379 | 869 | 376 | 7051 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc-1 sm+1 |
| PIDFF-W1 | SC kH=1.60+betaH=0.30 + GP kH=1.50+la=0.90 — both heading-up combos | 888 | 371 | 870 | 378 | 867 | 375 | 7049 | -2 | ✅ KEEP [S-Curve] | Δ-2. Grand Prix: acc-2 sm-1 |
| PIDFF-W2 | Fish vMaxCap=5.5+la=1.05 combo — slower+further lookahead for bowtie | 888 | 371 | 866 | 378 | 869 | 376 | 7048 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-4 sm+0 |
| PIDFF-W3 | All-track: SC la=0.75+kH=1.60 | Fish vMaxCap=5.5 | GP la=0.90+kH=1.50 | 887 | 371 | 866 | 378 | 867 | 375 | 7044 | -5 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-5. S-Curve: acc-1 sm+0; Figure-ish: acc-4 sm+0; Grand Prix: acc-2 sm-1 |

> **Session ended:** 2026-04-16T17:55:27.991218
> **Mode:** FULL (63 experiments)
> **Final rollingBest:** 7049 (gain +8 vs start 7041)
> **Kept:** 3  |  **Tried:** 63
> **S-Curve:**    acc=888 sm=371
> **Figure-ish:** acc=870 sm=378
> **Grand Prix:**  acc=869 sm=376
| PIDFF-X1 | SC kH=1.65 — push heading gain above W1's 1.60 (never tested alone) | 888 | 370 | 870 | 378 | 869 | 376 | 7051 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+0 sm-1 |
| PIDFF-X2 | SC betaHeading=0.35 — more heading filter (from 0.30, targets smooth) | 888 | 369 | 870 | 378 | 869 | 376 | 7050 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2 |
| PIDFF-X3 | SC maxSteerStep=0.05 — tighter rate limit (from 0.06, directly lifts smooth score) | 887 | 373 | 870 | 378 | 869 | 376 | 7053 | +1 | ✅ KEEP [S-Curve] | Δ+1. no component change |
| PIDFF-X4 | SC kTurnSlow=0.50 — slow more in turns (from 0.55, may improve apex acc) | 888 | 372 | 870 | 378 | 869 | 376 | 7053 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. S-Curve: acc+1 sm-1 |
| PIDFF-X5 | SC throttleAlpha=0.80 — more speed smoothing (from 0.75) | 887 | 373 | 870 | 378 | 869 | 376 | 7053 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. no component change |
| PIDFF-Y1 | Fish kH=1.30 — slight heading bump from 1.25 (isolated; H2 only tested combined) | 887 | 373 | 871 | 377 | 869 | 376 | 7053 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+1 sm-1 |
| PIDFF-Y2 | Fish betaHeading=0.40 — strong heading filter for bowtie stability | 887 | 373 | 869 | 377 | 869 | 376 | 7051 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-1 |
| PIDFF-Y3 | Fish steeringScale=0.55 — slightly less steering output (from 0.57 top-level) | 887 | 373 | 870 | 377 | 869 | 376 | 7052 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc+0 sm-1 |
| PIDFF-Y4 | Fish kTurnSlow=0.55 — speed control at turns (from 0.60, untested) | 887 | 373 | 869 | 377 | 869 | 376 | 7051 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-1 |
| PIDFF-Y5 | Fish betaSpeed=0.15 — more speed smoothing at bowtie (from 0.10) | 887 | 373 | 868 | 377 | 869 | 376 | 7050 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-2 sm-1 |
| PIDFF-Z1 | GP betaHeading=0.30 — more heading filter (from 0.25, untested) | 887 | 373 | 870 | 377 | 870 | 375 | 7052 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+1 sm-1 |
| PIDFF-Z2 | GP kV=1.00 — add velocity authority (from 0.90 default, like SC) | 887 | 373 | 870 | 377 | 868 | 376 | 7051 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm+0 |
| PIDFF-Z3 | GP maxSteerStep=0.06 — tighter rate limit (from 0.07, lifts smooth) | 887 | 373 | 870 | 377 | 866 | 378 | 7051 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-3 sm+2 |
| PIDFF-Z4 | GP vMaxCap=5.0 — slower at GP corners (from 5.5) | 887 | 373 | 870 | 377 | 868 | 375 | 7050 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-Z5 | GP kPH=0.10 — more projected heading (from 0.05) | 887 | 373 | 870 | 377 | 867 | 375 | 7049 | -4 | ❌ REJECT ALL (Grand Prix) | Δ-4. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-1 |
| PIDFF-AA1 | Fish kCT=0.45 — reduce cross-track overcorrection at bowtie (from 0.50) | 887 | 373 | 870 | 377 | 869 | 376 | 7052 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc+0 sm-1 |
| PIDFF-AA2 | Fish kPH=0.08 — more projected heading for bowtie (from 0.06, isolated) | 887 | 373 | 869 | 377 | 869 | 376 | 7051 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-1 |
| PIDFF-AA3 | Fish kH=1.30+betaSpeed=0.15 — double Fish: more heading + speed smoothing | 887 | 373 | 868 | 377 | 869 | 376 | 7050 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-2 sm-1 |
| PIDFF-AA4 | GP betaH=0.30+kV=1.00 — GP double: heading+velocity | 887 | 373 | 870 | 377 | 870 | 376 | 7053 | +0 | ✅ KEEP [Grand Prix] | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AA5 | GP betaH=0.30+maxSteerStep=0.06 — GP double smooth push (Z1+Z3 combo) | 887 | 373 | 870 | 377 | 867 | 377 | 7051 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-3 sm+1 |
| PIDFF-AB1 | Fish fixedInputCalib.steeringScale=0.55 — tighter hardware output (from 0.60) | 887 | 373 | 865 | 378 | 870 | 376 | 7049 | -4 | ❌ REJECT ALL (Figure-ish) | Δ-4. Figure-ish: acc-5 sm+0 |
| PIDFF-AB2 | GP betaSpeed=0.15 — more speed smoothing at GP curves (from 0.10 default, untested) | 887 | 373 | 870 | 377 | 869 | 376 | 7052 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm+0 |
| PIDFF-AB3 | GP throttleAlpha=0.75 — isolated GP speed alpha (from 0.60 default; R2 rejected combined) | 887 | 373 | 870 | 377 | 870 | 375 | 7052 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-AB4 | SC kPH=0.20 — more projected heading for SC (from 0.15; K3 tested combined, not isolated) | 887 | 372 | 870 | 377 | 870 | 376 | 7052 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+0 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AB5 | Fish kV=1.00 — more velocity authority at bowtie (from 0.90; R4 tested Fish+GP together) | 887 | 373 | 869 | 378 | 870 | 376 | 7053 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc-1 sm+0 |
| PIDFF-AB6 | Fish bypassMinScale=0.70 — tighter bowtie bypass threshold (from 0.65) | 887 | 373 | 869 | 378 | 870 | 376 | 7053 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc-1 sm+0 |
| PIDFF-AB7 | Grand combo: Fish kH=1.30+kCT=0.45+steeringScale=0.55 | GP betaH=0.30+maxSteerStep=0.06+kV=1.00 | 887 | 373 | 869 | 378 | 867 | 377 | 7051 | -2 | ❌ REJECT ALL (Figure-ish, Grand Prix) | Δ-2. Figure-ish: acc-1 sm+0; Grand Prix: acc-3 sm+1 |

> **Session ended:** 2026-04-16T21:51:56.673615
> **Mode:** FULL (90 experiments)
> **Final rollingBest:** 7053 (gain +0 vs start 7053)
> **Kept:** 1  |  **Tried:** 90
> **S-Curve:**    acc=887 sm=373
> **Figure-ish:** acc=870 sm=378
> **Grand Prix:**  acc=870 sm=376
| PIDFF-AC1 | SC kFF=0.20 — FIRST ever test of curvature feedforward on SC (built-in feature, always off!) | 883 | 373 | 870 | 377 | 870 | 376 | 7049 | -5 | ❌ REJECT ALL (S-Curve) | Δ-5. S-Curve: acc-4 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AC2 | SC kFF=0.30 — stronger curvature FF for SC S-curves | 881 | 371 | 870 | 377 | 870 | 376 | 7045 | -9 | ❌ REJECT ALL (S-Curve) | Δ-9. S-Curve: acc-6 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AC3 | SC kFF=0.50 — aggressive FF for SC (upper range) | 876 | 370 | 870 | 377 | 870 | 376 | 7039 | -15 | ❌ REJECT ALL (S-Curve) | Δ-15. S-Curve: acc-11 sm-3; Figure-ish: acc+0 sm-1 |
| PIDFF-AC4 | Fish kFF=0.20 — FIRST test of curvature FF on Fish bowtie | 887 | 373 | 839 | 377 | 870 | 376 | 7022 | -32 | ❌ REJECT ALL (Figure-ish) | Δ-32. Figure-ish: acc-31 sm-1 |
| PIDFF-AC1 | SC kFF=0.20 — FIRST ever test of curvature feedforward on SC (built-in feature, always off!) | 883 | 373 | 870 | 377 | 870 | 376 | 7049 | -5 | ❌ REJECT ALL (S-Curve) | Δ-5. S-Curve: acc-4 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AC2 | SC kFF=0.30 — stronger curvature FF for SC S-curves | 881 | 371 | 870 | 377 | 870 | 376 | 7045 | -9 | ❌ REJECT ALL (S-Curve) | Δ-9. S-Curve: acc-6 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AC3 | SC kFF=0.50 — aggressive FF for SC (upper range) | 876 | 370 | 870 | 377 | 870 | 376 | 7039 | -15 | ❌ REJECT ALL (S-Curve) | Δ-15. S-Curve: acc-11 sm-3; Figure-ish: acc+0 sm-1 |
| PIDFF-AC4 | Fish kFF=0.20 — FIRST test of curvature FF on Fish bowtie | 887 | 373 | 839 | 377 | 870 | 376 | 7022 | -32 | ❌ REJECT ALL (Figure-ish) | Δ-32. Figure-ish: acc-31 sm-1 |
| PIDFF-AC5 | Fish kFF=0.30 — stronger curvature FF for Fish | 887 | 373 | 820 | 376 | 870 | 376 | 7002 | -52 | ❌ REJECT ALL (Figure-ish) | Δ-52. Figure-ish: acc-50 sm-2 |
| PIDFF-AC6 | GP kFF=0.20 — FIRST test of curvature FF on GP tight corners | 887 | 373 | 870 | 377 | 861 | 375 | 7043 | -11 | ❌ REJECT ALL (Grand Prix) | Δ-11. Figure-ish: acc+0 sm-1; Grand Prix: acc-9 sm-1 |
| PIDFF-AD1 | SC kIH=0.02 — tiny integral to eliminate SC steady-state heading drift | 888 | 373 | 870 | 377 | 870 | 376 | 7054 | +0 | ✅ KEEP [S-Curve] | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AD2 | SC kIH=0.05 — stronger integral for SC | 886 | 373 | 870 | 377 | 870 | 376 | 7052 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-2 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AD3 | Fish kIH=0.02 — integral for Fish bowtie heading errors | 888 | 373 | 868 | 377 | 870 | 376 | 7052 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-2 sm-1 |
| PIDFF-AD4 | GP kIH=0.02 — integral for GP heading (GP has most systematic drift) | 888 | 373 | 870 | 377 | 870 | 376 | 7054 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AD5 | GP kIH=0.05 — stronger integral for GP | 888 | 373 | 870 | 377 | 868 | 375 | 7051 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-1 |
| PIDFF-AD6 | All-track kIH=0.02 — integral across all 3 tracks simultaneously | 888 | 373 | 868 | 377 | 870 | 376 | 7052 | -2 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-2. Figure-ish: acc-2 sm-1 |
| PIDFF-AE1 | SC betaPos=0.15 — more responsive position tracking on SC (default 0.20) | 880 | 372 | 870 | 377 | 870 | 376 | 7045 | -9 | ❌ REJECT ALL (S-Curve) | Δ-9. S-Curve: acc-8 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AE2 | SC betaPos=0.25 — smoother position tracking on SC | 884 | 346 | 870 | 377 | 870 | 376 | 7023 | -31 | ❌ REJECT ALL (S-Curve) | Δ-31. S-Curve: acc-4 sm-27; Figure-ish: acc+0 sm-1 |
| PIDFF-AE3 | SC betaPos=0.10 — very responsive position (less lag on SC curves) | 841 | 371 | 870 | 377 | 870 | 376 | 7005 | -49 | ❌ REJECT ALL (S-Curve) | Δ-49. S-Curve: acc-47 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AE4 | Fish betaPos=0.15 — more responsive position for bowtie transitions | 888 | 373 | 847 | 378 | 870 | 376 | 7032 | -22 | ❌ REJECT ALL (Figure-ish) | Δ-22. Figure-ish: acc-23 sm+0 |
| PIDFF-AE5 | Fish betaPos=0.25 — smoother position tracking for Fish | 888 | 373 | 869 | 376 | 870 | 376 | 7052 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-2 |
| PIDFF-AE6 | GP betaPos=0.15 — more responsive position for GP corners | 888 | 373 | 870 | 377 | 862 | 377 | 7047 | -7 | ❌ REJECT ALL (Grand Prix) | Δ-7. Figure-ish: acc+0 sm-1; Grand Prix: acc-8 sm+1 |
| PIDFF-AF1 | SC betaSpeed=0.15 — more speed smoothing on SC (never tested for SC) | 883 | 371 | 870 | 377 | 870 | 376 | 7047 | -7 | ❌ REJECT ALL (S-Curve) | Δ-7. S-Curve: acc-5 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AF2 | SC betaSpeed=0.08 — faster speed response on SC | 887 | 367 | 870 | 377 | 870 | 376 | 7047 | -7 | ❌ REJECT ALL (S-Curve) | Δ-7. S-Curve: acc-1 sm-6; Figure-ish: acc+0 sm-1 |
| PIDFF-AF3 | Fish betaSpeed=0.08 — faster speed response for Fish bowtie (currently 0.10) | 888 | 373 | 870 | 378 | 870 | 376 | 7055 | +1 | ❌ REJECT ALL (Figure-ish) | Δ+1. no component change |
| PIDFF-AF4 | GP betaSpeed=0.15 — more speed smoothing for GP | 888 | 373 | 870 | 377 | 869 | 376 | 7053 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm+0 |
| PIDFF-AG1 | SC kCT=0.55 — cross-track gain (NEVER changed from 0.60 on SC in all experiments!) | 888 | 373 | 870 | 377 | 870 | 376 | 7054 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AG2 | SC kCT=0.50 — lower cross-track for SC (less aggressive CT correction) | 888 | 371 | 870 | 377 | 870 | 376 | 7052 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AG3 | SC kCT=0.65 — higher cross-track for SC (more CT correction) | 887 | 373 | 870 | 377 | 870 | 376 | 7053 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AG4 | GP kCT=0.55 — cross-track gain NEVER isolated for GP (only tested in bad combos) | 888 | 373 | 870 | 377 | 869 | 375 | 7052 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-AG5 | GP kCT=0.50 — lower cross-track for GP | 888 | 373 | 870 | 377 | 870 | 375 | 7053 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-AG6 | GP kCT=0.65 — higher cross-track for GP | 888 | 373 | 870 | 377 | 870 | 376 | 7054 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AH1 | GP kTurnSlow=0.45 — slow more at GP turns (NEVER tested for GP; default 0.50) | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +2 | ✅ KEEP [Grand Prix] | Δ+2. Figure-ish: acc+0 sm-1 |
| PIDFF-AH2 | GP kTurnSlow=0.40 — even slower at GP turns | 888 | 373 | 870 | 377 | 871 | 376 | 7055 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-AH3 | GP kTurnSlow=0.55 — slightly faster at GP turns | 888 | 373 | 870 | 377 | 868 | 375 | 7051 | -5 | ❌ REJECT ALL (Grand Prix) | Δ-5. Figure-ish: acc+0 sm-1; Grand Prix: acc-3 sm-2 |
| PIDFF-AH4 | SC vMin=0.30 — lower min speed on SC (robot slows more at tight S-curves, default 0.35) | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AH5 | GP vMin=0.30 — lower min speed on GP corners | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AH6 | SC turnRef=0.9 — tighten turn threshold (default 1.1; affects kTurnSlow activation) | 886 | 367 | 870 | 377 | 871 | 377 | 7048 | -8 | ❌ REJECT ALL (S-Curve) | Δ-8. S-Curve: acc-2 sm-6; Figure-ish: acc+0 sm-1 |
| PIDFF-AI1 | Fish maxSteerStep=0.06 — smooth steering on Fish (only SC X3=0.05 tested; Fish default 0.07) | 888 | 373 | 869 | 379 | 871 | 377 | 7057 | +1 | ❌ REJECT ALL (Figure-ish) | Δ+1. Figure-ish: acc-1 sm+1 |
| PIDFF-AI2 | Fish maxSteerStep=0.05 — very tight steering on Fish (same as SC X3 KEEP) | 888 | 373 | 863 | 380 | 871 | 377 | 7052 | -4 | ❌ REJECT ALL (Figure-ish) | Δ-4. Figure-ish: acc-7 sm+2 |
| PIDFF-AI3 | GP maxSteerStep=0.06 — smooth steering on GP corners (NEVER tested for GP) | 888 | 373 | 870 | 377 | 869 | 378 | 7055 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm+1 |
| PIDFF-AI4 | Fish kH=1.20 — heading gain below current 1.25 (reduce bowtie oscillation) | 888 | 373 | 867 | 378 | 871 | 377 | 7054 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-3 sm+0 |
| PIDFF-AI5 | SC kH=1.55 — fine-grain between 1.50 (T1) and 1.60 (W1 KEEP) | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AI6 | SC kH=1.65 — push above current best 1.60 | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AJ1 | SC vMaxScale=0.95 — 5% speed reduction across SC (NEVER tested vMaxScale param!) | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AJ2 | SC vMaxScale=0.90 — 10% speed reduction on SC | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AJ3 | Fish vMaxScale=0.95 — 5% speed reduction on Fish | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AJ4 | GP vMaxScale=0.95 — 5% speed reduction on GP | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AJ5 | Fish alphaOffset=-0.05 — reduce Fish steering offset (never isolated; current=-0.08 default) | 888 | 373 | 869 | 376 | 871 | 377 | 7054 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-2 |
| PIDFF-AJ6 | Fish alphaOffset=-0.10 — increase Fish steering offset (same as SC+GP) | 888 | 373 | 869 | 378 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc-1 sm+0 |
| PIDFF-AJ7 | GP vMaxCap=5.0 — slower speed cap on GP (from 5.5; tested Z4 but state was different) | 888 | 373 | 870 | 377 | 871 | 375 | 7054 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-2 |
| PIDFF-AJ8 | Fish kTurnSlow=0.65 — allow faster speed at bowtie approach (from 0.60) | 888 | 373 | 867 | 377 | 871 | 377 | 7053 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-3 sm-1 |
| PIDFF-AK1 | Fish vSoft=0.70 — lower soft speed limit on Fish (default 0.80; Fish already fast at acc=870) | 888 | 373 | 869 | 377 | 871 | 377 | 7055 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm-1 |
| PIDFF-AK2 | SC vSoft=0.70 — lower soft limit on SC for smoother corner entry | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AK3 | SC lookaheadCurvGain=0.3 — stronger lookahead reduction in tight curves (default 0.5) | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AK4 | SC lookaheadCurvGain=0.7 — weaker lookahead reduction in curves | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AK5 | SC kFF=0.20+ffLookaheadDist=6.0 — SC FF with shorter lookahead (default 8.0) | 883 | 373 | 870 | 377 | 871 | 377 | 7051 | -5 | ❌ REJECT ALL (S-Curve) | Δ-5. S-Curve: acc-5 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AK6 | GP kFF=0.20+ffLookaheadDist=6.0 — GP FF with shorter lookahead for tight corners | 888 | 373 | 870 | 377 | 864 | 377 | 7049 | -7 | ❌ REJECT ALL (Grand Prix) | Δ-7. Figure-ish: acc+0 sm-1; Grand Prix: acc-7 sm+0 |
| PIDFF-AK7 | SC kFF=0.20+ffBrakeGain=0.5 — SC FF with stronger braking on curves (default 0.3) | 883 | 371 | 870 | 377 | 871 | 377 | 7049 | -7 | ❌ REJECT ALL (S-Curve) | Δ-7. S-Curve: acc-5 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AK8 | GP kFF=0.20+ffBrakeGain=0.5 — GP FF with stronger braking on GP corners | 888 | 373 | 870 | 377 | 861 | 376 | 7045 | -11 | ❌ REJECT ALL (Grand Prix) | Δ-11. Figure-ish: acc+0 sm-1; Grand Prix: acc-10 sm-1 |
| PIDFF-AL1 | GP betaHeading=0.35 — more heading smoothing on GP (from 0.30 AA4 KEEP) | 888 | 373 | 870 | 377 | 871 | 376 | 7055 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-AL2 | SC betaHeading=0.35 — more heading smoothing on SC (from 0.30 W1 KEEP) | 884 | 368 | 870 | 377 | 871 | 377 | 7047 | -9 | ❌ REJECT ALL (S-Curve) | Δ-9. S-Curve: acc-4 sm-5; Figure-ish: acc+0 sm-1 |
| PIDFF-AL3 | GP kH=1.40 — slightly lower GP heading gain (from 1.45) | 888 | 373 | 870 | 377 | 869 | 377 | 7054 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm+0 |
| PIDFF-AL4 | Fish bypassMinScale=0.60 — tighter bypass threshold (0.65 current, 0.70 rejected AB6) | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AM1 | SC kFF=0.20+kCT=0.55 — SC feedforward + tighter cross-track (top-2 SC unknowns) | 872 | 371 | 870 | 377 | 871 | 377 | 7038 | -18 | ❌ REJECT ALL (S-Curve) | Δ-18. S-Curve: acc-16 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AM2 | SC kFF=0.20+kIH=0.02 — SC feedforward AND integral (both new features) | 874 | 372 | 870 | 377 | 871 | 377 | 7041 | -15 | ❌ REJECT ALL (S-Curve) | Δ-15. S-Curve: acc-14 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AM3 | SC kFF=0.20+betaPos=0.15 — SC feedforward + more responsive position tracking | 884 | 369 | 870 | 377 | 871 | 377 | 7048 | -8 | ❌ REJECT ALL (S-Curve) | Δ-8. S-Curve: acc-4 sm-4; Figure-ish: acc+0 sm-1 |
| PIDFF-AM4 | GP kFF=0.20+kCT=0.55 — GP feedforward + cross-track (both never tested isolated for GP) | 888 | 373 | 870 | 377 | 861 | 376 | 7045 | -11 | ❌ REJECT ALL (Grand Prix) | Δ-11. Figure-ish: acc+0 sm-1; Grand Prix: acc-10 sm-1 |
| PIDFF-AM5 | GP kFF=0.20+kTurnSlow=0.45 — GP anticipatory steer + slowdown at tight corners | 888 | 373 | 870 | 377 | 861 | 376 | 7045 | -11 | ❌ REJECT ALL (Grand Prix) | Δ-11. Figure-ish: acc+0 sm-1; Grand Prix: acc-10 sm-1 |
| PIDFF-AM6 | GP kFF=0.20+kIH=0.02 — GP feedforward AND integral (most promising dual feature) | 888 | 373 | 870 | 377 | 860 | 376 | 7044 | -12 | ❌ REJECT ALL (Grand Prix) | Δ-12. Figure-ish: acc+0 sm-1; Grand Prix: acc-11 sm-1 |
| PIDFF-AM7 | Fish kFF=0.20+maxSteerStep=0.06 — Fish FF + smoother steering | 888 | 373 | 837 | 379 | 871 | 377 | 7025 | -31 | ❌ REJECT ALL (Figure-ish) | Δ-31. Figure-ish: acc-33 sm+1 |
| PIDFF-AM8 | Fish kFF=0.20+kIH=0.02 — Fish feedforward AND integral | 888 | 373 | 839 | 377 | 871 | 377 | 7025 | -31 | ❌ REJECT ALL (Figure-ish) | Δ-31. Figure-ish: acc-31 sm-1 |
| PIDFF-AM9 | All-track kFF=0.20 — curvature FF on all 3 tracks simultaneously | 874 | 372 | 839 | 377 | 861 | 376 | 6999 | -57 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-57. S-Curve: acc-14 sm-1; Figure-ish: acc-31 sm-1; Grand Prix: acc-10 sm-1 |
| PIDFF-AM10 | All-track kFF=0.20+kIH=0.02 — both built-in features enabled on all tracks (grand finale) | 874 | 372 | 839 | 377 | 860 | 376 | 6998 | -58 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-58. S-Curve: acc-14 sm-1; Figure-ish: acc-31 sm-1; Grand Prix: acc-11 sm-1 |
| PIDFF-AN1 | SC kFF=0.05 — tiny curvature FF on SC (0.20 hurt, try minimal dose) | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AN2 | SC kFF=0.10 — small curvature FF on SC | 886 | 373 | 870 | 377 | 871 | 377 | 7054 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-2 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AN3 | Fish kFF=0.05 — tiny FF on Fish (0.20 hurt badly, try minimal) | 888 | 373 | 864 | 377 | 871 | 377 | 7050 | -6 | ❌ REJECT ALL (Figure-ish) | Δ-6. Figure-ish: acc-6 sm-1 |
| PIDFF-AN4 | Fish kFF=0.10 — small FF on Fish | 888 | 373 | 856 | 378 | 871 | 377 | 7043 | -13 | ❌ REJECT ALL (Figure-ish) | Δ-13. Figure-ish: acc-14 sm+0 |
| PIDFF-AN5 | GP kFF=0.05 — tiny FF on GP | 888 | 373 | 870 | 377 | 870 | 377 | 7055 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm+0 |
| PIDFF-AN6 | GP kFF=0.10 — small FF on GP | 888 | 373 | 870 | 377 | 866 | 376 | 7050 | -6 | ❌ REJECT ALL (Grand Prix) | Δ-6. Figure-ish: acc+0 sm-1; Grand Prix: acc-5 sm-1 |
| PIDFF-AN7 | GP kFF=0.15 — medium-small FF on GP | 888 | 373 | 870 | 377 | 865 | 377 | 7050 | -6 | ❌ REJECT ALL (Grand Prix) | Δ-6. Figure-ish: acc+0 sm-1; Grand Prix: acc-6 sm+0 |
| PIDFF-AO1 | SC kPH=0.10 — less projected heading for SC (from 0.15) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +1 | ✅ KEEP [S-Curve] | Δ+1. Figure-ish: acc+0 sm-1 |
| PIDFF-AO2 | SC kPH=0.20 — more projected heading for SC (AB4 was combo, not isolated) | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AO3 | SC kPH=0.25 — strong projected heading for SC (universal default) | 886 | 370 | 870 | 377 | 871 | 377 | 7051 | -6 | ❌ REJECT ALL (S-Curve) | Δ-6. S-Curve: acc-2 sm-4; Figure-ish: acc+0 sm-1 |
| PIDFF-AO4 | Fish kPH=0.04 — less projected heading for Fish (from 0.06) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AO5 | Fish kPH=0.08 — more projected heading for Fish | 888 | 374 | 869 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm-1 |
| PIDFF-AO6 | Fish kPH=0.10 — stronger projected heading for Fish | 888 | 374 | 868 | 376 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-2 sm-2 |
| PIDFF-AO7 | GP kPH=0.03 — less projected heading for GP (from 0.05) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AO8 | GP kPH=0.08 — more projected heading for GP | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-AO9 | GP kPH=0.10 — stronger projected heading for GP | 888 | 374 | 870 | 377 | 869 | 376 | 7054 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-1 |
| PIDFF-AP1 | SC kV=0.95 — slightly lower velocity authority on SC (from 1.00) | 888 | 366 | 870 | 377 | 871 | 377 | 7049 | -8 | ❌ REJECT ALL (S-Curve) | Δ-8. S-Curve: acc+0 sm-8; Figure-ish: acc+0 sm-1 |
| PIDFF-AP2 | SC kV=1.05 — higher velocity authority on SC | 879 | 373 | 870 | 377 | 871 | 377 | 7047 | -10 | ❌ REJECT ALL (S-Curve) | Δ-10. S-Curve: acc-9 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AP3 | Fish kV=0.95 — slightly higher velocity authority for Fish (from 0.90 default) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AP4 | Fish kV=1.00 — full velocity authority for Fish (AB5 was combo, retry isolated) | 888 | 374 | 869 | 378 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc-1 sm+0 |
| PIDFF-AP5 | Fish kV=1.05 — above-unity velocity authority for Fish | 888 | 374 | 869 | 378 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc-1 sm+0 |
| PIDFF-AP6 | GP kV=0.95 — slightly lower velocity authority on GP (from 1.00 AA4) | 888 | 374 | 870 | 377 | 869 | 375 | 7053 | -4 | ❌ REJECT ALL (Grand Prix) | Δ-4. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-2 |
| PIDFF-AQ1 | SC throttleAlpha=0.70 — less speed smoothing on SC (from 0.75) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ2 | SC throttleAlpha=0.80 — more speed smoothing on SC | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ3 | SC throttleAlpha=0.65 — much less speed smoothing on SC | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ4 | Fish throttleAlpha=0.75 — more speed smoothing for Fish (from 0.70) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ5 | Fish throttleAlpha=0.65 — less speed smoothing for Fish | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ6 | Fish throttleAlpha=0.60 — minimum speed smoothing for Fish | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ7 | GP throttleAlpha=0.65 — slightly higher speed smoothing for GP (from 0.60; AB3=0.75 rejected) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AQ8 | GP throttleAlpha=0.70 — more speed smoothing for GP | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AR1 | SC lookaheadScale=0.75 — shorter lookahead on SC (from 0.80) | 888 | 372 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AR2 | SC lookaheadScale=0.70 — even shorter lookahead on SC | 871 | 371 | 870 | 377 | 871 | 377 | 7037 | -20 | ❌ REJECT ALL (S-Curve) | Δ-20. S-Curve: acc-17 sm-3; Figure-ish: acc+0 sm-1 |
| PIDFF-AR3 | SC lookaheadScale=0.85 — slightly longer lookahead on SC | 886 | 373 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-2 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AR4 | Fish lookaheadScale=1.00 — shorter lookahead for Fish (from 1.05 V3 KEEP) | 888 | 374 | 867 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-3 sm-1 |
| PIDFF-AR5 | Fish lookaheadScale=1.10 — longer lookahead for Fish (V4=1.10 was different state) | 888 | 374 | 869 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm-1 |
| PIDFF-AR6 | Fish lookaheadScale=1.15 — much longer lookahead for Fish | 888 | 374 | 867 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-3 sm-1 |
| PIDFF-AR7 | GP lookaheadScale=0.90 — shorter lookahead for GP (from 0.95) | 888 | 374 | 870 | 377 | 867 | 375 | 7051 | -6 | ❌ REJECT ALL (Grand Prix) | Δ-6. Figure-ish: acc+0 sm-1; Grand Prix: acc-4 sm-2 |
| PIDFF-AR8 | GP lookaheadScale=1.00 — longer lookahead for GP | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AS1 | SC steeringScale=0.60 — reduce SC steering scale (SC currently uses default ~0.62) | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AS2 | SC steeringScale=0.58 — stronger SC steering reduction | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AS3 | SC steeringScale=0.64 — slightly more steering on SC | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AS4 | Fish steeringScale=0.58 — less steering on Fish (from 0.60) | 888 | 374 | 868 | 378 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-2 sm+0 |
| PIDFF-AS5 | Fish steeringScale=0.62 — more steering on Fish (from 0.60) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AS6 | GP steeringScale=0.48 — less steering on GP (from 0.50) | 888 | 374 | 870 | 377 | 869 | 377 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm+0 |
| PIDFF-AS7 | GP steeringScale=0.52 — more steering on GP (from 0.50) | 888 | 374 | 870 | 377 | 872 | 376 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1; Grand Prix: acc+1 sm-1 |
| PIDFF-AT1 | SC kH=1.70 — try universal default heading gain on SC (was best before W1) | 886 | 372 | 870 | 377 | 871 | 377 | 7053 | -4 | ❌ REJECT ALL (S-Curve) | Δ-4. S-Curve: acc-2 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AT2 | SC kH=1.45 — much lower heading gain on SC | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AT3 | SC kH=1.50 — T1 KEEP value (W1 improved to 1.60 but worth re-verifying alone) | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AT4 | Fish kH=1.30 — higher heading gain for Fish (from 1.25) | 888 | 374 | 871 | 377 | 871 | 377 | 7058 | +1 | ❌ REJECT ALL (Figure-ish) | Δ+1. Figure-ish: acc+1 sm-1 |
| PIDFF-AT5 | Fish kH=1.15 — very low heading gain for Fish (below 1.20) | 888 | 374 | 864 | 378 | 871 | 377 | 7052 | -5 | ❌ REJECT ALL (Figure-ish) | Δ-5. Figure-ish: acc-6 sm+0 |
| PIDFF-AT6 | GP kH=1.35 — lower heading gain for GP (below 1.40) | 888 | 374 | 870 | 377 | 865 | 378 | 7052 | -5 | ❌ REJECT ALL (Grand Prix) | Δ-5. Figure-ish: acc+0 sm-1; Grand Prix: acc-6 sm+1 |
| PIDFF-AT7 | GP kH=1.50 — higher heading gain for GP (from 1.45) | 888 | 374 | 870 | 377 | 872 | 376 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1; Grand Prix: acc+1 sm-1 |
| PIDFF-AU1 | SC kTurnSlow=0.50 — slower at SC S-curves (from 0.55; default) | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+0 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AU2 | SC kTurnSlow=0.45 — much slower at SC tight curves | 861 | 372 | 870 | 377 | 871 | 377 | 7028 | -29 | ❌ REJECT ALL (S-Curve) | Δ-29. S-Curve: acc-27 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AU3 | SC kTurnSlow=0.60 — faster at SC curves (from 0.55) | 883 | 372 | 870 | 377 | 871 | 377 | 7050 | -7 | ❌ REJECT ALL (S-Curve) | Δ-7. S-Curve: acc-5 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AU4 | Fish kTurnSlow=0.55 — slower at Fish bowtie (from 0.60) | 888 | 374 | 869 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm-1 |
| PIDFF-AU5 | Fish kTurnSlow=0.70 — faster at Fish approach (above tested 0.65) | 888 | 374 | 865 | 377 | 871 | 377 | 7052 | -5 | ❌ REJECT ALL (Figure-ish) | Δ-5. Figure-ish: acc-5 sm-1 |
| PIDFF-AU6 | GP kTurnSlow=0.35 — very slow at GP tight corners (from 0.50) | 888 | 374 | 870 | 377 | 870 | 375 | 7054 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-2 |
| PIDFF-AU7 | GP kTurnSlow=0.60 — faster at GP turns (from 0.50) | 888 | 374 | 870 | 377 | 868 | 375 | 7052 | -5 | ❌ REJECT ALL (Grand Prix) | Δ-5. Figure-ish: acc+0 sm-1; Grand Prix: acc-3 sm-2 |
| PIDFF-AV1 | SC kLookSpeed=0.15 — slower lookahead adaptation on SC (default 0.20) | 874 | 368 | 870 | 377 | 871 | 377 | 7037 | -20 | ❌ REJECT ALL (S-Curve) | Δ-20. S-Curve: acc-14 sm-6; Figure-ish: acc+0 sm-1 |
| PIDFF-AV2 | SC kLookSpeed=0.25 — faster lookahead adaptation on SC | 880 | 373 | 870 | 377 | 871 | 377 | 7048 | -9 | ❌ REJECT ALL (S-Curve) | Δ-9. S-Curve: acc-8 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AV3 | Fish kLookSpeed=0.15 — slower lookahead adaptation for Fish | 888 | 374 | 857 | 377 | 871 | 377 | 7044 | -13 | ❌ REJECT ALL (Figure-ish) | Δ-13. Figure-ish: acc-13 sm-1 |
| PIDFF-AV4 | GP kLookSpeed=0.15 — slower lookahead adaptation for GP | 888 | 374 | 870 | 377 | 860 | 375 | 7044 | -13 | ❌ REJECT ALL (Grand Prix) | Δ-13. Figure-ish: acc+0 sm-1; Grand Prix: acc-11 sm-2 |
| PIDFF-AV5 | SC lookaheadMin=1.0 — shorter minimum lookahead on SC (default 1.2) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AV6 | SC lookaheadMax=4.0 — shorter max lookahead on SC (default 4.5) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AW1 | Fish bypassMaxScale=1.25 — tighter upper bypass scale on Fish (from 1.35 default) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AW2 | Fish bypassMaxScale=1.45 — wider upper bypass scale on Fish | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AW3 | Fish corridorHalfWidth=1.0 — tighter obstacle corridor on Fish (default 1.2) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AW4 | Fish corridorHalfWidth=1.4 — wider obstacle corridor on Fish | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AW5 | GP corridorHalfWidth=1.0 — tighter obstacle corridor on GP | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AW6 | Fish rejoinCTThresh=0.4 — rejoin path sooner after obstacle bypass (default 0.6) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AX1 | SC vSoft=0.65 — lower soft speed limit on SC (from 0.80) | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AX2 | SC vSoft=0.60 — even lower soft speed limit on SC | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-AX3 | SC vSoft=0.90 — higher soft speed limit on SC | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+0 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AX4 | GP vSoft=0.70 — lower soft speed limit on GP (from 0.80 default) | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-AX5 | GP vSoft=0.65 — even lower soft speed limit on GP | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-AX6 | Fish vMin=0.30 — lower minimum speed for Fish bowtie (default 0.35) | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AX7 | SC vMin=0.25 — even lower min speed on SC tight curves | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AX8 | SC turnRef=0.9 — tighter turn threshold on SC (default 1.1; lowers kTurnSlow activation) | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AY1 | SC kCT=0.55+kH=1.65 — SC cross-track + higher heading (both promising) | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AY2 | SC kCT=0.55+kPH=0.20 — SC cross-track + projected heading | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AY3 | SC kCT=0.55+betaPos=0.15 — SC cross-track + more responsive position | 879 | 373 | 870 | 377 | 871 | 377 | 7047 | -10 | ❌ REJECT ALL (S-Curve) | Δ-10. S-Curve: acc-9 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AY4 | SC kCT=0.55+kTurnSlow=0.50 — SC cross-track + slower turns | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+0 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AY5 | SC kH=1.65+betaPos=0.15 — SC higher heading + responsive position | 880 | 370 | 870 | 377 | 871 | 377 | 7045 | -12 | ❌ REJECT ALL (S-Curve) | Δ-12. S-Curve: acc-8 sm-4; Figure-ish: acc+0 sm-1 |
| PIDFF-AY6 | SC betaPos=0.15+kIH=0.02 — SC responsive position + integral heading | 882 | 372 | 870 | 377 | 871 | 377 | 7049 | -8 | ❌ REJECT ALL (S-Curve) | Δ-8. S-Curve: acc-6 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-AY7 | SC kH=1.65+kCT=0.55+kTurnSlow=0.50 — SC triple heading/CT/speed | 886 | 373 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-2 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-AY8 | SC kPH=0.20+kH=1.65 — SC both heading gains pushed higher | 886 | 371 | 870 | 377 | 871 | 377 | 7052 | -5 | ❌ REJECT ALL (S-Curve) | Δ-5. S-Curve: acc-2 sm-3; Figure-ish: acc+0 sm-1 |
| PIDFF-AZ1 | GP kCT=0.55+kTurnSlow=0.45 — GP cross-track + slower at turns | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AZ2 | GP kCT=0.55+betaPos=0.15 — GP cross-track + responsive position | 888 | 374 | 870 | 377 | 863 | 377 | 7049 | -8 | ❌ REJECT ALL (Grand Prix) | Δ-8. Figure-ish: acc+0 sm-1; Grand Prix: acc-8 sm+0 |
| PIDFF-AZ3 | GP kCT=0.55+kPH=0.08 — GP cross-track + projected heading | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-AZ4 | GP kTurnSlow=0.45+vMin=0.30 — GP slower turns + lower min speed | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Figure-ish: acc+0 sm-1 |
| PIDFF-AZ5 | GP kTurnSlow=0.45+betaPos=0.15 — GP slower turns + responsive position | 888 | 374 | 870 | 377 | 863 | 377 | 7049 | -8 | ❌ REJECT ALL (Grand Prix) | Δ-8. Figure-ish: acc+0 sm-1; Grand Prix: acc-8 sm+0 |
| PIDFF-AZ6 | GP kH=1.40+kCT=0.55 — GP lower heading + cross-track | 888 | 374 | 870 | 377 | 869 | 376 | 7054 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-1 |
| PIDFF-AZ7 | GP kH=1.40+kTurnSlow=0.45 — GP lower heading + slower turns | 888 | 374 | 870 | 377 | 869 | 377 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm+0 |
| PIDFF-AZ8 | GP betaPos=0.15+kIH=0.02 — GP responsive position + integral heading | 888 | 374 | 870 | 377 | 863 | 377 | 7049 | -8 | ❌ REJECT ALL (Grand Prix) | Δ-8. Figure-ish: acc+0 sm-1; Grand Prix: acc-8 sm+0 |
| PIDFF-BA1 | Fish maxSteerStep=0.06+kH=1.20 — Fish smooth steering + lower heading | 888 | 374 | 867 | 379 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-3 sm+1 |
| PIDFF-BA2 | Fish maxSteerStep=0.06+kTurnSlow=0.65 — Fish smooth steering + faster approach | 888 | 374 | 866 | 379 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-4 sm+1 |
| PIDFF-BA3 | Fish kH=1.20+betaPos=0.15 — Fish lower heading + responsive position | 888 | 374 | 844 | 379 | 871 | 377 | 7033 | -24 | ❌ REJECT ALL (Figure-ish) | Δ-24. Figure-ish: acc-26 sm+1 |
| PIDFF-BA4 | Fish kH=1.20+kIH=0.02 — Fish lower heading + integral | 888 | 374 | 866 | 378 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-4 sm+0 |
| PIDFF-BA5 | Fish kTurnSlow=0.65+betaPos=0.15 — Fish faster approach + responsive position | 888 | 374 | 851 | 378 | 871 | 377 | 7039 | -18 | ❌ REJECT ALL (Figure-ish) | Δ-18. Figure-ish: acc-19 sm+0 |
| PIDFF-BA6 | Fish betaPos=0.15+maxSteerStep=0.06 — Fish responsive position + smooth steering | 888 | 374 | 843 | 380 | 871 | 377 | 7033 | -24 | ❌ REJECT ALL (Figure-ish) | Δ-24. Figure-ish: acc-27 sm+2 |
| PIDFF-BB1 | SC kPH=0.20+kCT=0.55 — SC both passive heading gains | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-BB2 | GP kPH=0.08+kCT=0.55 — GP both passive heading gains | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-BB3 | GP kPH=0.08+kTurnSlow=0.45 — GP projected heading + slower turns | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-BB4 | SC kIH=0.02+kCT=0.55 — SC integral + cross-track tighter | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-BB5 | GP kIH=0.02+kCT=0.55 — GP integral + cross-track (two untested params) | 888 | 374 | 870 | 377 | 871 | 376 | 7056 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-BB6 | GP kIH=0.02+kTurnSlow=0.45 — GP integral + slow turns | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-BC1 | SC throttleAlpha=0.70+betaPos=0.15 — SC less speed smooth + responsive position | 882 | 373 | 870 | 377 | 871 | 377 | 7050 | -7 | ❌ REJECT ALL (S-Curve) | Δ-7. S-Curve: acc-6 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-BC2 | GP throttleAlpha=0.65+betaPos=0.15 — GP higher throttle smooth + responsive position | 888 | 374 | 870 | 377 | 863 | 377 | 7049 | -8 | ❌ REJECT ALL (Grand Prix) | Δ-8. Figure-ish: acc+0 sm-1; Grand Prix: acc-8 sm+0 |
| PIDFF-BC3 | GP throttleAlpha=0.65+kCT=0.55 — GP throttle smooth + cross-track | 888 | 374 | 870 | 377 | 871 | 376 | 7056 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-BC4 | Fish throttleAlpha=0.75+maxSteerStep=0.06 — Fish more speed smooth + smooth steering | 888 | 374 | 869 | 379 | 871 | 377 | 7058 | +1 | ❌ REJECT ALL (Figure-ish) | Δ+1. Figure-ish: acc-1 sm+1 |
| PIDFF-BD1 | SC lookaheadScale=0.75+kH=1.65 — SC shorter lookahead + higher heading | 889 | 371 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+1 sm-3; Figure-ish: acc+0 sm-1 |
| PIDFF-BD2 | SC lookaheadScale=0.75+kCT=0.55 — SC shorter lookahead + cross-track | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-BD3 | GP lookaheadScale=0.90+kCT=0.55 — GP shorter lookahead + cross-track | 888 | 374 | 870 | 377 | 866 | 375 | 7050 | -7 | ❌ REJECT ALL (Grand Prix) | Δ-7. Figure-ish: acc+0 sm-1; Grand Prix: acc-5 sm-2 |
| PIDFF-BD4 | GP lookaheadScale=0.90+kTurnSlow=0.45 — GP shorter lookahead + slower turns | 888 | 374 | 870 | 377 | 867 | 375 | 7051 | -6 | ❌ REJECT ALL (Grand Prix) | Δ-6. Figure-ish: acc+0 sm-1; Grand Prix: acc-4 sm-2 |
| PIDFF-BE1 | SC kCT=0.70 — higher cross-track on SC (above default 0.60) | 887 | 374 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0; Figure-ish: acc+0 sm-1 |
| PIDFF-BE2 | SC kCT=0.45 — very low cross-track on SC | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2; Figure-ish: acc+0 sm-1 |
| PIDFF-BE3 | GP kCT=0.70 — higher cross-track on GP | 888 | 374 | 870 | 377 | 869 | 376 | 7054 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-1 |
| PIDFF-BE4 | SC steeringScale=0.58+kCT=0.55 — SC reduce steering input + cross-track | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-BE5 | GP steeringScale=0.48+kCT=0.55 — GP reduce steering input + cross-track | 888 | 374 | 870 | 377 | 869 | 376 | 7054 | -3 | ❌ REJECT ALL (Grand Prix) | Δ-3. Figure-ish: acc+0 sm-1; Grand Prix: acc-2 sm-1 |
| PIDFF-BF1 | SC kCT=0.55+kH=1.65+betaPos=0.15 — SC triple (cross-track, heading, position) | 878 | 371 | 870 | 377 | 871 | 377 | 7044 | -13 | ❌ REJECT ALL (S-Curve) | Δ-13. S-Curve: acc-10 sm-3; Figure-ish: acc+0 sm-1 |
| PIDFF-BF2 | SC kCT=0.55+kH=1.65+kIH=0.02 — SC triple (cross-track, heading, integral) | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-BF3 | GP kCT=0.55+kTurnSlow=0.45+betaPos=0.15 — GP triple (CT, slow turns, position) | 888 | 374 | 870 | 377 | 863 | 377 | 7049 | -8 | ❌ REJECT ALL (Grand Prix) | Δ-8. Figure-ish: acc+0 sm-1; Grand Prix: acc-8 sm+0 |
| PIDFF-BF4 | GP kCT=0.55+kTurnSlow=0.45+kIH=0.02 — GP triple (CT, slow turns, integral) | 888 | 374 | 870 | 377 | 871 | 376 | 7056 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Figure-ish: acc+0 sm-1; Grand Prix: acc+0 sm-1 |
| PIDFF-BF5 | Fish maxSteerStep=0.06+kH=1.20+betaPos=0.15 — Fish triple | 888 | 374 | 856 | 380 | 871 | 377 | 7046 | -11 | ❌ REJECT ALL (Figure-ish) | Δ-11. Figure-ish: acc-14 sm+2 |
| PIDFF-BF6 | GP kPH=0.08+kCT=0.55+kTurnSlow=0.45 — GP passive control triple | 888 | 374 | 870 | 377 | 870 | 376 | 7055 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Figure-ish: acc+0 sm-1; Grand Prix: acc-1 sm-1 |
| PIDFF-BG1 | All-track betaPos=0.15 — more responsive position tracking on ALL 3 tracks | 882 | 372 | 847 | 378 | 863 | 377 | 7019 | -38 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-38. S-Curve: acc-6 sm-2; Figure-ish: acc-23 sm+0; Grand Prix: acc-8 sm+0 |
| PIDFF-BG2 | All-track kIH=0.02+betaPos=0.15 — integral + position on all tracks | 882 | 372 | 848 | 378 | 863 | 377 | 7020 | -37 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-37. S-Curve: acc-6 sm-2; Figure-ish: acc-22 sm+0; Grand Prix: acc-8 sm+0 |
| PIDFF-BG3 | SC kCT=0.55+GP kCT=0.55 — reduce cross-track on both SC and GP simultaneously | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-BG4 | SC kCT=0.55+GP kCT=0.55+GP kTurnSlow=0.45 — SC+GP control combo | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve, Grand Prix) | Δ-2. S-Curve: acc-1 sm-1; Figure-ish: acc+0 sm-1 |
| PIDFF-BG5 | SC kH=1.65+Fish kH=1.20+GP kH=1.40 — all heading gains nudged to new range | 887 | 372 | 867 | 378 | 869 | 377 | 7050 | -7 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-7. S-Curve: acc-1 sm-2; Figure-ish: acc-3 sm+0; Grand Prix: acc-2 sm+0 |
| PIDFF-BG6 | All-track betaSpeed=0.08 — faster speed response on all tracks | 887 | 370 | 870 | 378 | 869 | 375 | 7049 | -8 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-8. S-Curve: acc-1 sm-4; Grand Prix: acc-2 sm-2 |

> **Session ended:** 2026-04-17T00:57:26.364377
> **Mode:** FULL (294 experiments)
> **Final rollingBest:** 7057 (gain +3 vs start 7054)
> **Kept:** 3  |  **Tried:** 294
> **S-Curve:**    acc=888 sm=374
> **Figure-ish:** acc=870 sm=378
> **Grand Prix:**  acc=871 sm=377
| PIDFF-BH1 | SC kH=1.62 — fine between 1.60(current) and 1.65(BD1 peak); new baseline kPH=0.10 | 888 | 373 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+0 sm-1 |
| PIDFF-BH2 | SC kH=1.65 — isolated with new baseline (kPH=0.10+kIH=0.02 active); AI6 was old baseline | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2 |
| PIDFF-BH3 | SC kH=1.63 — very fine-grain toward BD1 peak | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1 |
| PIDFF-BH4 | SC lookaheadScale=0.77 — gentle reduction (BD1 used 0.75, smooth dropped; try softer) | 888 | 372 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2 |
| PIDFF-BH5 | SC lookaheadScale=0.75+kH=1.62 — BD1 variant with softer kH (BD1=1.65 lost smooth) | 889 | 372 | 870 | 377 | 871 | 377 | 7056 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc+1 sm-2 |
| PIDFF-BH6 | SC kH=1.65+kIH=0.01 — peak kH with slightly lighter integral (half of current 0.02) | 888 | 372 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2 |
| PIDFF-BH7 | SC kCT=0.55 — re-test with kPH=0.10 active (AG1 delta=0 but ran with kPH=0.15) | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1 |
| PIDFF-BH8 | SC kH=1.62+kPH=0.08 — push kPH further down with higher kH | 887 | 372 | 870 | 377 | 871 | 377 | 7054 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc-1 sm-2 |
| PIDFF-BH9 | SC kH=1.65+kCT=0.55 — high heading + cross-track with new kPH=0.10 baseline | 887 | 373 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1 |
| PIDFF-BH10 | SC lookaheadScale=0.75+kH=1.60 — BD1 lookahead but original kH (isolate lookahead effect) | 888 | 372 | 870 | 377 | 871 | 377 | 7055 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc+0 sm-2 |
| PIDFF-BI1 | Fish kH=1.27 — tiny step up from 1.25; less smooth penalty than 1.30 | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BI2 | Fish kH=1.28 — fine-grain; balance between 1.25 and 1.30 | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BI3 | Fish kH=1.30+betaHeading=0.30 — kH push + less heading smoothing (may restore smooth) | 888 | 374 | 871 | 377 | 871 | 377 | 7058 | +1 | ✅ KEEP [Figure-ish] | Δ+1. no component change |
| PIDFF-BI4 | Fish kH=1.30+maxSteerStep=0.05 — kH push + smooth steering to preserve smooth score | 888 | 374 | 857 | 380 | 871 | 377 | 7047 | -11 | ❌ REJECT ALL (Figure-ish) | Δ-11. Figure-ish: acc-14 sm+3 |
| PIDFF-BI5 | Fish kH=1.30+kPH=0.05 — kH push + slightly more projected heading | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +1 | ✅ KEEP [Figure-ish] | Δ+1. no component change |
| PIDFF-BI6 | Fish lookaheadScale=1.07 — fine between 1.05(KEEP) and 1.10(AR5 delta=-1) | 888 | 374 | 870 | 378 | 871 | 377 | 7058 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm+0 |
| PIDFF-BI7 | Fish betaHeading=0.30 — isolated heading smoothing reduction (may improve acc+smooth) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BI8 | Fish kTurnSlow=0.62 — slightly faster at bowtie approach (from 0.60) | 888 | 374 | 868 | 377 | 871 | 377 | 7055 | -4 | ❌ REJECT ALL (Figure-ish) | Δ-4. Figure-ish: acc-3 sm-1 |
| PIDFF-BJ1 | GP kCT=0.55 — re-test; AG4 ran with old kTurnSlow=0.50, now 0.45 in baseline | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. no component change |
| PIDFF-BJ2 | GP kH=1.42 — fine-grain between 1.40(delta=-2) and 1.45(current) | 888 | 374 | 871 | 378 | 870 | 376 | 7057 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc-1 sm-1 |
| PIDFF-BJ3 | GP kPH=0.06 — fine between 0.05(current) and 0.08(tested delta=-2) | 888 | 374 | 871 | 378 | 870 | 376 | 7057 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc-1 sm-1 |
| PIDFF-BJ4 | GP kTurnSlow=0.42 — fine between 0.40(AH2 delta=-1) and 0.45(KEEP) | 888 | 374 | 871 | 378 | 871 | 376 | 7058 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc+0 sm-1 |
| PIDFF-BJ5 | GP lookaheadScale=0.92 — fine between 0.90(delta=-2) and 0.95(current) | 888 | 374 | 871 | 378 | 870 | 376 | 7057 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc-1 sm-1 |
| PIDFF-BJ6 | GP kIH=0.02 — re-test; AD4 delta=0 with old kTurnSlow=0.50, now 0.45 | 888 | 374 | 871 | 378 | 870 | 376 | 7057 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc-1 sm-1 |
| PIDFF-BJ7 | GP steeringScale=0.51 — fine between 0.50(current) and 0.52(AS7 delta=0) | 888 | 374 | 871 | 378 | 871 | 376 | 7058 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc+0 sm-1 |
| PIDFF-BK1 | SC kH=1.62+kCT=0.55 — fine kH + cross-track with new kPH=0.10 baseline | 887 | 373 | 871 | 378 | 871 | 377 | 7057 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1 |
| PIDFF-BK2 | SC kH=1.62+betaPos=0.15 — fine kH + responsive position | 880 | 374 | 871 | 378 | 871 | 377 | 7051 | -8 | ❌ REJECT ALL (S-Curve) | Δ-8. S-Curve: acc-8 sm+0 |
| PIDFF-BK3 | Fish kH=1.30+kTurnSlow=0.62 — peak heading + faster approach to bowtie | 888 | 374 | 868 | 377 | 871 | 377 | 7055 | -4 | ❌ REJECT ALL (Figure-ish) | Δ-4. Figure-ish: acc-3 sm-1 |
| PIDFF-BK4 | GP kCT=0.55+kPH=0.06 — GP cross-track + projected heading fine-grain | 888 | 374 | 871 | 378 | 871 | 376 | 7058 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc+0 sm-1 |
| PIDFF-BK5 | GP kTurnSlow=0.42+kCT=0.55 — GP fine turn speed + cross-track | 888 | 374 | 871 | 378 | 871 | 376 | 7058 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc+0 sm-1 |
| PIDFF-BK6 | SC kH=1.62+kIH=0.03 — fine kH + stronger integral (kIH=0.02 currently in) | 887 | 373 | 871 | 378 | 871 | 377 | 7057 | -2 | ❌ REJECT ALL (S-Curve) | Δ-2. S-Curve: acc-1 sm-1 |
| PIDFF-BK7 | Fish kH=1.28+betaHeading=0.30 — fine kH + less heading smoothing | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BK8 | SC kPH=0.08+kCT=0.55 — push kPH further + cross-track | 887 | 374 | 871 | 378 | 871 | 377 | 7058 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0 |
| PIDFF-BK9 | GP kH=1.42+kCT=0.55 — GP fine heading + cross-track | 888 | 374 | 871 | 378 | 870 | 377 | 7058 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc-1 sm+0 |
| PIDFF-BK10 | SC kH=1.65+kIH=0.02+kPH=0.08 — SC triple fine-tune: heading peak + integral + less projection | 887 | 371 | 871 | 378 | 871 | 377 | 7055 | -4 | ❌ REJECT ALL (S-Curve) | Δ-4. S-Curve: acc-1 sm-3 |

> **Session ended:** 2026-04-17T10:27:24.076288
> **Mode:** FULL (329 experiments)
> **Final rollingBest:** 7059 (gain +2 vs start 7057)
> **Kept:** 2  |  **Tried:** 329
> **S-Curve:**    acc=888 sm=374
> **Figure-ish:** acc=871 sm=378
> **Grand Prix:**  acc=871 sm=377
| PIDFF-BL1 | Fish kCT=0.52 — re-test cross-track with new kH=1.30+betaH=0.30+kPH=0.05 baseline | 888 | 374 | 871 | 377 | 871 | 377 | 7058 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc+0 sm-1 |
| PIDFF-BL2 | Fish kCT=0.48 — slightly less cross-track with new baseline | 888 | 374 | 872 | 377 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+1 sm-1 |
| PIDFF-BL3 | Fish steeringScale=0.58 — up from 0.57 (old tests ran with kH=1.25) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL4 | Fish steeringScale=0.56 — down from 0.57 with new aggressive kH=1.30 | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL5 | Fish lookaheadScale=1.03 — gentle reduction from 1.05 with new baseline | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-1 |
| PIDFF-BL6 | Fish lookaheadScale=1.08 — increase from 1.05 with new baseline | 888 | 374 | 870 | 377 | 871 | 377 | 7057 | -2 | ❌ REJECT ALL (Figure-ish) | Δ-2. Figure-ish: acc-1 sm-1 |
| PIDFF-BL7 | Fish bypassMinScale=0.60 — less bypass with new heading params | 888 | 374 | 872 | 377 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. Figure-ish: acc+1 sm-1 |
| PIDFF-BL8 | Fish bypassMinScale=0.70 — more bypass with new heading params | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL9 | Fish throttleAlpha=0.65 — less throttle smoothing (more responsive throttle) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL10 | Fish throttleAlpha=0.75 — more throttle smoothing (less oscillation) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL11 | Fish kH=1.32 — slightly higher heading with new betaH=0.30+kPH=0.05 baseline | 888 | 374 | 871 | 377 | 871 | 377 | 7058 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc+0 sm-1 |
| PIDFF-BL12 | Fish kH=1.28 — fine-grain with new betaH=0.30+kPH=0.05 (BI2 ran with OLD betaH=0.35) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL13 | Fish kPH=0.04 — push projected heading even lower (was 0.06→0.05 helped smooth) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL14 | Fish kPH=0.03 — very aggressive reduction of projected heading | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +1 | ✅ KEEP [Figure-ish] | Δ+1. no component change |
| PIDFF-BL15 | Fish betaHeading=0.28 — even less heading smoothing than BI3 KEEP (0.30) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm+0 |
| PIDFF-BL16 | Fish kTurnSlow=0.58 — slightly slower bowtie approach with new baseline | 888 | 374 | 869 | 378 | 871 | 377 | 7057 | -3 | ❌ REJECT ALL (Figure-ish) | Δ-3. Figure-ish: acc-3 sm+0 |
| PIDFF-BL17 | Fish kIH=0.02 — add integral to Fish (helped SC; new baseline may respond differently) | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm+0 |
| PIDFF-BL18 | Fish kH=1.30+kCT=0.52 — heading peak + slightly more cross-track | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (Figure-ish) | Δ+0. no component change |
| PIDFF-BL19 | Fish kH=1.32+betaHeading=0.28 — push both heading gain and smoothing | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm+0 |
| PIDFF-BL20 | Fish kPH=0.04+steeringScale=0.58 — less projection + wider steering | 888 | 374 | 871 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (Figure-ish) | Δ-1. Figure-ish: acc-1 sm+0 |
| PIDFF-BM1 | SC throttleAlpha=0.70 — less throttle smoothing (more responsive, may gain acc) | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. no component change |
| PIDFF-BM2 | SC throttleAlpha=0.80 — more throttle smoothing (less oscillation, may gain smooth) | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. no component change |
| PIDFF-BM3 | SC kV=0.95 — slightly less velocity tracking (loosen speed constraint) | 888 | 366 | 872 | 378 | 871 | 377 | 7052 | -8 | ❌ REJECT ALL (S-Curve) | Δ-8. S-Curve: acc+0 sm-8 |
| PIDFF-BM4 | SC kV=1.05 — slightly more velocity tracking | 879 | 373 | 872 | 378 | 871 | 377 | 7050 | -10 | ❌ REJECT ALL (S-Curve) | Δ-10. S-Curve: acc-9 sm-1 |
| PIDFF-BM5 | SC maxSteerStep=0.06 — slightly more steer freedom (X3 KEEP was 0.05) | 888 | 371 | 872 | 378 | 871 | 377 | 7057 | -3 | ❌ REJECT ALL (S-Curve) | Δ-3. S-Curve: acc+0 sm-3 |
| PIDFF-BM6 | SC maxSteerStep=0.04 — slightly tighter steer (smoother but slower correction) | 887 | 374 | 872 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0 |
| PIDFF-BM7 | SC kIH=0.01 — lighter integral than AD1 KEEP (0.02); test if less is more | 887 | 374 | 872 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0 |
| PIDFF-BM8 | SC kIH=0.03 — stronger integral than AD1 KEEP; BH9 ran with kIH=0.03 but also kH=1.65 | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (S-Curve) | Δ+0. no component change |
| PIDFF-BM9 | SC alphaOffset=-0.08 — less steering calibration offset (was -0.10) | 888 | 364 | 872 | 378 | 871 | 377 | 7050 | -10 | ❌ REJECT ALL (S-Curve) | Δ-10. S-Curve: acc+0 sm-10 |
| PIDFF-BM10 | SC alphaOffset=-0.12 — more steering calibration offset | 887 | 374 | 872 | 378 | 871 | 377 | 7059 | -1 | ❌ REJECT ALL (S-Curve) | Δ-1. S-Curve: acc-1 sm+0 |
| PIDFF-BN1 | GP betaHeading=0.25 — less heading smoothing (more heading responsiveness) | 888 | 374 | 872 | 378 | 867 | 376 | 7055 | -5 | ❌ REJECT ALL (Grand Prix) | Δ-5. Grand Prix: acc-4 sm-1 |
| PIDFF-BN2 | GP betaHeading=0.35 — more heading smoothing (AA4 KEEP was 0.30→KEEP vs 0.25) | 888 | 374 | 872 | 378 | 871 | 376 | 7059 | -1 | ❌ REJECT ALL (Grand Prix) | Δ-1. Grand Prix: acc+0 sm-1 |
| PIDFF-BN3 | GP kH=1.47 — fine between 1.45(current) and 1.50(delta=-1 region) | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. no component change |
| PIDFF-BN4 | GP kH=1.43 — fine below current, near sweet spot | 888 | 374 | 872 | 378 | 870 | 376 | 7058 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc-1 sm-1 |
| PIDFF-BN5 | GP Ndetect=3 — look further ahead on GP (more preview points) | 888 | 374 | 872 | 378 | 871 | 375 | 7058 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc+0 sm-2 |
| PIDFF-BN6 | GP throttleAlpha=0.75 — more throttle smoothing on GP (may gain smooth) | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. no component change |
| PIDFF-BN7 | GP throttleAlpha=0.65 — less throttle smoothing (more responsive throttle) | 888 | 374 | 872 | 378 | 871 | 377 | 7060 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. no component change |
| PIDFF-BN8 | GP alphaOffset=-0.08 — less steering bias offset (was -0.10) | 888 | 374 | 872 | 378 | 872 | 376 | 7060 | +0 | ❌ REJECT ALL (Grand Prix) | Δ+0. Grand Prix: acc+1 sm-1 |
| PIDFF-BN9 | GP vMaxCap=5.0 — reduce max speed cap on GP (more control at corners) | 888 | 374 | 872 | 378 | 871 | 375 | 7058 | -2 | ❌ REJECT ALL (Grand Prix) | Δ-2. Grand Prix: acc+0 sm-2 |
| PIDFF-BN10 | GP vMaxCap=6.0 — increase max speed cap on GP (more throughput) | 888 | 374 | 872 | 378 | 866 | 376 | 7054 | -6 | ❌ REJECT ALL (Grand Prix) | Δ-6. Grand Prix: acc-5 sm-1 |

> **Session ended:** 2026-04-17T11:08:02.066697
> **Mode:** FULL (369 experiments)
> **Final rollingBest:** 7060 (gain +1 vs start 7059)
> **Kept:** 1  |  **Tried:** 369
> **S-Curve:**    acc=888 sm=374
> **Figure-ish:** acc=872 sm=378
> **Grand Prix:**  acc=871 sm=377
