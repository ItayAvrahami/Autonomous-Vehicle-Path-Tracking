# MPC Experiment Results
> Started: 2026-04-15T22:14:01.876788
> rollingBest at start: 7040
> SMOKE_ONLY: True  |  Experiments: 5

| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |
|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| MPC-S2 | F-ish useMPC=True mpcTurnRate=0.35 (lower — angular rate may be overestimated) | 0 | 0 | 211 | 176 | 0 | 0 | 776 | -6264 | ❌ REJECT(COLLISION) | Δ-6264. S-Curve: acc-878 sm-371; Figure-ish: acc-658 sm-201; Grand Prix: acc-869 sm-376 |
| MPC-S3 | F-ish useMPC=True mpcTurnRate=0.65 (higher — test if robot turns faster than modeled) | 0 | 0 | 0 | 0 | 869 | 376 | 2345 | -4695 | ❌ REJECT(COLLISION) | Δ-4695. S-Curve: acc-878 sm-371; Figure-ish: acc-869 sm-377 |
| MPC-S4 | GP useMPC=True mpcTurnRate=0.50 (smoke on GP — same default calibration) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| MPC-S2 | F-ish useMPC=True mpcTurnRate=0.35 (lower — angular rate may be overestimated) | 0 | 0 | 211 | 176 | 0 | 0 | 776 | -6264 | ❌ REJECT(COLLISION) | Δ-6264. S-Curve: acc-878 sm-371; Figure-ish: acc-658 sm-201; Grand Prix: acc-869 sm-376 |
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | -4691 | ❌ REJECT(COLLISION) | Δ-4691. Figure-ish: acc-869 sm-377; Grand Prix: acc-869 sm-376 |
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 878 | 371 | 351 | 202 | 869 | 376 | 5636 | -1404 | ❌ REJECT(PROGRESS) | Δ-1404. Figure-ish: acc-518 sm-175 |
| MPC-S2 | F-ish useMPC=True mpcTurnRate=0.35 (lower — angular rate may be overestimated) | 878 | 371 | 211 | 176 | 869 | 376 | 5470 | -1570 | ❌ REJECT(PROGRESS) | Δ-1570. Figure-ish: acc-658 sm-201 |
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 878 | 371 | 351 | 202 | 869 | 376 | 5636 | +5636 | ❌ REJECT(PROGRESS) | Δ+5636. S-Curve: acc+878 sm+371; Figure-ish: acc+351 sm+202; Grand Prix: acc+869 sm+376 |
| MPC-A1 | F-ish useMPC=True mpcTurnRate=0.25 (lower bound — angular rate calibration sweep) | 878 | 371 | 485 | 283 | 0 | 0 | 3061 | +3061 | ❌ REJECT(COLLISION) | Δ+3061. S-Curve: acc+878 sm+371; Figure-ish: acc+485 sm+283 |
| MPC-S2 | F-ish useMPC=True mpcTurnRate=0.35 (lower — angular rate may be overestimated) | 878 | 371 | 211 | 176 | 869 | 376 | 5470 | +5470 | ❌ REJECT(PROGRESS) | Δ+5470. S-Curve: acc+878 sm+371; Figure-ish: acc+211 sm+176; Grand Prix: acc+869 sm+376 |
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 0 | 0 | 351 | 202 | 869 | 376 | 3287 | +3287 | ❌ REJECT(COLLISION) | Δ+3287. Figure-ish: acc+351 sm+202; Grand Prix: acc+869 sm+376 |

> **Session ended:** 2026-04-16T00:14:22.858527
> **Final rollingBest:** 0 (gain +0 vs start 0)
> **Kept:** 0  |  **Tried:** 1
> **S-Curve:**    acc=0 sm=0
> **Figure-ish:** acc=0 sm=0
> **Grand Prix:**  acc=0 sm=0
| MPC-S1 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline on bowtie) | 869 | 376 | 349 | 201 | 869 | 376 | 5629 | +5629 | ❌ REJECT(PROGRESS) | Δ+5629. S-Curve: acc+869 sm+376; Figure-ish: acc+349 sm+201; Grand Prix: acc+869 sm+376 |

> **Session ended:** 2026-04-16T00:30:27.768892
> **Final rollingBest:** 0 (gain +0 vs start 0)
> **Kept:** 0  |  **Tried:** 1
> **S-Curve:**    acc=0 sm=0
> **Figure-ish:** acc=0 sm=0
> **Grand Prix:**  acc=0 sm=0
| MPC-S1 | S-Curve useMPC=True mpcTurnRate=0.75 (smart init: tight turns, kSteering=1.0) | 707 | 344 | 869 | 377 | 869 | 376 | 6842 | +6842 | 🆕 NEW HIGH | Δ+6842. Figure-ish: acc+869 sm+377; Grand Prix: acc+869 sm+376 |
| MPC-S2 | Grand Prix useMPC=True mpcTurnRate=0.40 (smart init: wide turns, kSteering=1.24) | 720 | 344 | 869 | 377 | 525 | 277 | 5847 | -995 | ❌ REJECT(PROGRESS) | Δ-995. S-Curve: acc+13 sm+0; Figure-ish: acc+869 sm+377; Grand Prix: acc+525 sm+277 |

> **Session ended:** 2026-04-16T00:50:21.363770
> **Final rollingBest:** 6842 (gain +6842 vs start 0)
> **Kept:** 1  |  **Tried:** 2
> **S-Curve:**    acc=707 sm=344
> **Figure-ish:** acc=0 sm=0
> **Grand Prix:**  acc=0 sm=0
| MPC-A1 | F-ish useMPC=True mpcTurnRate=0.25 (lower bound — angular rate calibration sweep) | 878 | 371 | 414 | 243 | 869 | 376 | 5218 | +5218 | ❌ REJECT(COLLISION) | Δ+5218. S-Curve: acc+878 sm+371; Figure-ish: acc+414 sm+243; Grand Prix: acc+869 sm+376 |
| MPC-A2 | F-ish useMPC=True mpcTurnRate=0.30 (lower range — calibration sweep) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | +2349 | ❌ REJECT(COLLISION) | Δ+2349. S-Curve: acc+878 sm+371 |
| MPC-A1 | F-ish useMPC=True mpcTurnRate=0.25 (lower bound — angular rate calibration sweep) | 878 | 371 | 414 | 243 | 0 | 0 | 2873 | +2873 | ❌ REJECT(COLLISION) | Δ+2873. S-Curve: acc+878 sm+371; Figure-ish: acc+414 sm+243 |
| MPC-A1 | F-ish useMPC=True mpcTurnRate=0.25 (lower bound — angular rate calibration sweep) | 878 | 371 | 0 | 0 | 0 | 0 | 2349 | +2349 | ❌ REJECT(COLLISION) | Δ+2349. S-Curve: acc+878 sm+371 |
| MPC-A2 | F-ish useMPC=True mpcTurnRate=0.30 (lower range — calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A3 | F-ish useMPC=True mpcTurnRate=0.35 (low-mid — calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A4 | F-ish useMPC=True mpcTurnRate=0.40 (mid-low — calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A5 | F-ish useMPC=True mpcTurnRate=0.45 (just below default — calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A6 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A7 | F-ish useMPC=True mpcTurnRate=0.55 (just above default — calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A8 | F-ish useMPC=True mpcTurnRate=0.60 (mid-high — calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A9 | F-ish useMPC=True mpcTurnRate=0.70 (high — upper range calibration sweep) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-B1 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=3 (short — fast decisions, low latency) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-B2 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=5 (above default — more foresight) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-B3 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=6 (extended foresight) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-B4 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=7 (max horizon — long-range planning) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-C1 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=5 (fewer candidates — fast but coarse) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-C2 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=9 (above default — finer search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-C3 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=11 (fine steer resolution) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-C4 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=13 (max candidates — finest search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-D1 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=0.50 (lower weight — less aggressive CTE correction) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-D2 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=1.50 (above default — stronger CTE correction) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-D3 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=2.00 (high weight — dominant CTE objective) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-D4 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=3.00 (max weight — CTE-dominant planner) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-E1 | F-ish useMPC=True mpcTurnRate=0.50 W_HEAD=0.20 (low — less heading correction) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-E2 | F-ish useMPC=True mpcTurnRate=0.50 W_HEAD=0.60 (above default — stronger heading alignment) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-E3 | F-ish useMPC=True mpcTurnRate=0.50 W_HEAD=0.80 (high heading weight) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-E4 | F-ish useMPC=True mpcTurnRate=0.50 W_HEAD=1.20 (max — heading-dominant planner) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-F1 | F-ish useMPC=True mpcTurnRate=0.50 W_SMOOTH=0.10 (less smoothing — more responsive steering) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-F2 | F-ish useMPC=True mpcTurnRate=0.50 W_SMOOTH=0.80 (above default — smoother steering) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-F3 | F-ish useMPC=True mpcTurnRate=0.50 W_SMOOTH=1.20 (high smoothing — may improve smoothness score) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-F4 | F-ish useMPC=True mpcTurnRate=0.50 W_SMOOTH=1.50 (max — strongly penalize steering changes) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-G1 | F-ish useMPC=True mpcTurnRate=0.50 W_DISCOUNT=0.85 (strong decay — heavily weights near future) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-G2 | F-ish useMPC=True mpcTurnRate=0.50 W_DISCOUNT=0.90 (moderate decay) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-G3 | F-ish useMPC=True mpcTurnRate=0.50 W_DISCOUNT=1.00 (no decay — all steps equally weighted) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-H1 | GP useMPC=True mpcTurnRate=0.40 (bracket low — GP angular rate calibration) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-H2 | GP useMPC=True mpcTurnRate=0.50 (default — GP calibration baseline) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-H3 | GP useMPC=True mpcTurnRate=0.60 (bracket high — GP angular rate calibration) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-I1 | S-Curve useMPC=True mpcTurnRate=0.40 (bracket low — S-Curve angular rate calibration) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT(COLLISION) | Δ+0. no component change |
| MPC-A1 | F-ish useMPC=True mpcTurnRate=0.25 (lower bound — angular rate calibration sweep) | 878 | 371 | 414 | 243 | 869 | 376 | 5218 | +5218 | ❌ REJECT(COLLISION) | Δ+5218. S-Curve: acc+878 sm+371; Figure-ish: acc+414 sm+243; Grand Prix: acc+869 sm+376 |
| MPC-A2 | F-ish useMPC=True mpcTurnRate=0.30 (lower range — calibration sweep) | 878 | 371 | 345 | 175 | 869 | 376 | 5603 | +5603 | ❌ REJECT(PROGRESS) | Δ+5603. S-Curve: acc+878 sm+371; Figure-ish: acc+345 sm+175; Grand Prix: acc+869 sm+376 |
| MPC-A3 | F-ish useMPC=True mpcTurnRate=0.35 (low-mid — calibration sweep) | 878 | 371 | 501 | 283 | 869 | 376 | 5422 | +5422 | ❌ REJECT(COLLISION) | Δ+5422. S-Curve: acc+878 sm+371; Figure-ish: acc+501 sm+283; Grand Prix: acc+869 sm+376 |
| MPC-A4 | F-ish useMPC=True mpcTurnRate=0.40 (mid-low — calibration sweep) | 878 | 371 | 225 | 177 | 869 | 376 | 5485 | +5485 | ❌ REJECT(PROGRESS) | Δ+5485. S-Curve: acc+878 sm+371; Figure-ish: acc+225 sm+177; Grand Prix: acc+869 sm+376 |
| MPC-A5 | F-ish useMPC=True mpcTurnRate=0.45 (just below default — calibration sweep) | 878 | 371 | 352 | 202 | 869 | 376 | 5637 | +5637 | ❌ REJECT(PROGRESS) | Δ+5637. S-Curve: acc+878 sm+371; Figure-ish: acc+352 sm+202; Grand Prix: acc+869 sm+376 |
| MPC-A6 | F-ish useMPC=True mpcTurnRate=0.50 (default — calibration baseline) | 878 | 371 | 349 | 201 | 869 | 376 | 5633 | +5633 | ❌ REJECT(PROGRESS) | Δ+5633. S-Curve: acc+878 sm+371; Figure-ish: acc+349 sm+201; Grand Prix: acc+869 sm+376 |
| MPC-A7 | F-ish useMPC=True mpcTurnRate=0.55 (just above default — calibration sweep) | 878 | 371 | 1 | 156 | 869 | 376 | 5162 | +5162 | ❌ REJECT(PROGRESS) | Δ+5162. S-Curve: acc+878 sm+371; Figure-ish: acc+1 sm+156; Grand Prix: acc+869 sm+376 |
| MPC-A8 | F-ish useMPC=True mpcTurnRate=0.60 (mid-high — calibration sweep) | 878 | 371 | 13 | 159 | 869 | 376 | 5177 | +5177 | ❌ REJECT(PROGRESS) | Δ+5177. S-Curve: acc+878 sm+371; Figure-ish: acc+13 sm+159; Grand Prix: acc+869 sm+376 |
| MPC-A9 | F-ish useMPC=True mpcTurnRate=0.70 (high — upper range calibration sweep) | 878 | 371 | 0 | 154 | 869 | 376 | 5159 | +5159 | ❌ REJECT(COLLISION) | Δ+5159. S-Curve: acc+878 sm+371; Figure-ish: acc+0 sm+154; Grand Prix: acc+869 sm+376 |
| MPC-B1 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=3 (short — fast decisions, low latency) | 878 | 371 | 212 | 201 | 869 | 376 | 5496 | +5496 | ❌ REJECT(PROGRESS) | Δ+5496. S-Curve: acc+878 sm+371; Figure-ish: acc+212 sm+201; Grand Prix: acc+869 sm+376 |
| MPC-B2 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=5 (above default — more foresight) | 878 | 371 | 209 | 175 | 869 | 376 | 5467 | +5467 | ❌ REJECT(PROGRESS) | Δ+5467. S-Curve: acc+878 sm+371; Figure-ish: acc+209 sm+175; Grand Prix: acc+869 sm+376 |
| MPC-B3 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=6 (extended foresight) | 878 | 371 | 96 | 187 | 869 | 376 | 5366 | +5366 | ❌ REJECT(PROGRESS) | Δ+5366. S-Curve: acc+878 sm+371; Figure-ish: acc+96 sm+187; Grand Prix: acc+869 sm+376 |
| MPC-B4 | F-ish useMPC=True mpcTurnRate=0.50 mpcHorizon=7 (max horizon — long-range planning) | 878 | 371 | 83 | 316 | 869 | 376 | 5715 | +5715 | ❌ REJECT(PROGRESS) | Δ+5715. S-Curve: acc+878 sm+371; Figure-ish: acc+83 sm+316; Grand Prix: acc+869 sm+376 |
| MPC-C1 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=5 (fewer candidates — fast but coarse) | 878 | 371 | 349 | 178 | 869 | 376 | 5610 | +5610 | ❌ REJECT(PROGRESS) | Δ+5610. S-Curve: acc+878 sm+371; Figure-ish: acc+349 sm+178; Grand Prix: acc+869 sm+376 |
| MPC-C2 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=9 (above default — finer search) | 878 | 371 | 365 | 199 | 869 | 376 | 5647 | +5647 | ❌ REJECT(PROGRESS) | Δ+5647. S-Curve: acc+878 sm+371; Figure-ish: acc+365 sm+199; Grand Prix: acc+869 sm+376 |
| MPC-C3 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=11 (fine steer resolution) | 878 | 371 | 346 | 201 | 869 | 376 | 5630 | +5630 | ❌ REJECT(PROGRESS) | Δ+5630. S-Curve: acc+878 sm+371; Figure-ish: acc+346 sm+201; Grand Prix: acc+869 sm+376 |
| MPC-C4 | F-ish useMPC=True mpcTurnRate=0.50 mpcCandidates=13 (max candidates — finest search) | 878 | 371 | 209 | 175 | 869 | 376 | 5467 | +5467 | ❌ REJECT(PROGRESS) | Δ+5467. S-Curve: acc+878 sm+371; Figure-ish: acc+209 sm+175; Grand Prix: acc+869 sm+376 |
| MPC-D1 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=0.50 (lower weight — less aggressive CTE correction) | 878 | 371 | 317 | 201 | 869 | 376 | 5601 | +5601 | ❌ REJECT(PROGRESS) | Δ+5601. S-Curve: acc+878 sm+371; Figure-ish: acc+317 sm+201; Grand Prix: acc+869 sm+376 |
| MPC-D2 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=1.50 (above default — stronger CTE correction) | 878 | 371 | 358 | 200 | 869 | 376 | 5641 | +5641 | ❌ REJECT(PROGRESS) | Δ+5641. S-Curve: acc+878 sm+371; Figure-ish: acc+358 sm+200; Grand Prix: acc+869 sm+376 |
| MPC-D3 | F-ish useMPC=True mpcTurnRate=0.50 W_CTE=2.00 (high weight — dominant CTE objective) | 878 | 371 | 354 | 175 | 869 | 376 | 5612 | +5612 | ❌ REJECT(PROGRESS) | Δ+5612. S-Curve: acc+878 sm+371; Figure-ish: acc+354 sm+175; Grand Prix: acc+869 sm+376 |
| MPC-A1 | mpcTurnRate bracket 1 — SC=0.50, Fish=0.15, GP=0.25 (low end all tracks) | 719 | 350 | 0 | 0 | 0 | 0 | 1569 | +1569 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+1569. S-Curve: acc+719 sm+350 |
| MPC-A2 | mpcTurnRate bracket 2 — SC=0.60, Fish=0.20, GP=0.30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| MPC-A3 | mpcTurnRate bracket 3 — SC=0.70, Fish=0.25, GP=0.35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +0 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ+0. no component change |
| MPC-A4 | mpcTurnRate bracket 4 — SC=0.75, Fish=0.30, GP=0.40 (near estimated best per track) | 720 | 344 | 345 | 175 | 525 | 277 | 4410 | +4410 | ✅ KEEP [S-Curve, Figure-ish, Grand Prix] | Δ+4410. no component change |
| MPC-A5 | mpcTurnRate bracket 5 — SC=0.80, Fish=0.35, GP=0.45 | 731 | 329 | 501 | 283 | 588 | 294 | 4346 | -64 | ✅ KEEP [S-Curve, Grand Prix] | Δ-64. Figure-ish: acc+156 sm+108 |
| MPC-A6 | mpcTurnRate bracket 6 — SC=0.90, Fish=0.40, GP=0.55 | 718 | 328 | 225 | 177 | 646 | 316 | 3917 | -429 | ✅ KEEP [Grand Prix] | Δ-429. S-Curve: acc-13 sm-1; Figure-ish: acc-120 sm+2 |
| MPC-A7 | mpcTurnRate bracket 7 — SC=1.00, Fish=0.45, GP=0.65 (upper end all tracks) | 781 | 338 | 352 | 202 | 687 | 335 | 3643 | -274 | ✅ KEEP [Figure-ish] | Δ-274. S-Curve: acc+50 sm+9; Grand Prix: acc+41 sm+19 |
| MPC-B1 | W_CTE low — SC=0.50, Fish=1.50, GP=0.50 (less path force, SC/GP looser) | 753 | 357 | 247 | 175 | 709 | 336 | 4725 | +1082 | ✅ KEEP [S-Curve, Grand Prix] | Δ+1082. Figure-ish: acc-105 sm-27 |
| MPC-B2 | W_CTE mid — SC=1.50, Fish=2.50, GP=1.50 (stronger correction) | 717 | 365 | 420 | 242 | 645 | 316 | 4290 | -435 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-435. S-Curve: acc-36 sm+8; Figure-ish: acc+68 sm+40; Grand Prix: acc-64 sm-20 |
| MPC-B3 | W_CTE high — SC=2.50, Fish=3.50, GP=2.50 (dominant path-following) | 721 | 332 | 244 | 176 | 656 | 316 | 3952 | -773 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish, Grand Prix) | Δ-773. S-Curve: acc-32 sm-25; Figure-ish: acc-108 sm-26; Grand Prix: acc-53 sm-20 |
| MPC-C1 | W_HEAD low — SC=0.20, Fish=0.40, GP=0.20 (loose heading alignment) | 751 | 347 | 352 | 202 | 565 | 297 | 3979 | -746 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish, Grand Prix) | Δ-746. S-Curve: acc-2 sm-10; Grand Prix: acc-144 sm-39 |
| MPC-C2 | W_HEAD mid — SC=0.60, Fish=0.80, GP=0.60 (balanced heading) | 793 | 334 | 568 | 316 | 483 | 310 | 5144 | +419 | ✅ KEEP [S-Curve, Figure-ish] | Δ+419. Grand Prix: acc-226 sm-26 |
| MPC-C3 | W_HEAD high — SC=1.20, Fish=1.40, GP=1.20 (dominant heading alignment) | 800 | 363 | 3 | 157 | 714 | 356 | 4904 | -240 | ✅ KEEP [S-Curve, Grand Prix] | Δ-240. Figure-ish: acc-565 sm-159 |
| MPC-D1 | W_SMOOTH low — all tracks=0.10 (aggressive, prioritise path over smoothness) | 817 | 363 | 4 | 156 | 120 | 242 | 3607 | -1297 | ✅ KEEP [S-Curve] | Δ-1297. Figure-ish: acc-564 sm-160; Grand Prix: acc-594 sm-114 |
| MPC-D2 | W_SMOOTH high — all tracks=1.50 (smooth steering, better smooth score) | 799 | 364 | 344 | 203 | 633 | 334 | 4825 | +1218 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+1218. S-Curve: acc-18 sm+1; Figure-ish: acc-224 sm-113; Grand Prix: acc-81 sm-22 |
| MPC-E1 | mpcHorizon medium — SC=5, Fish=6, GP=5 (Fish gets extra foresight) | 758 | 369 | 361 | 193 | 7 | 239 | 3910 | +303 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix:COLLISION) | Δ+303. S-Curve: acc-59 sm+6; Figure-ish: acc-207 sm-123; Grand Prix: acc-707 sm-117 |
| MPC-E2 | mpcHorizon extended — SC=6, Fish=7, GP=6 | 853 | 370 | 0 | 160 | 8 | 251 | 3547 | -60 | ✅ KEEP [S-Curve] | Δ-60. Figure-ish: acc-568 sm-156; Grand Prix: acc-706 sm-105 |
| MPC-B2 | W_CTE mid — SC=1.50, Fish=2.50, GP=1.50 (stronger correction) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -4725 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ-4725. S-Curve: acc-753 sm-357; Figure-ish: acc-352 sm-202; Grand Prix: acc-709 sm-336 |
| MPC-E3 | mpcHorizon max — SC=7, Fish=8, GP=7 (maximum foresight for all tracks) | 831 | 371 | 798 | 358 | 89 | 297 | 5520 | +1973 | ✅ KEEP [Figure-ish] | Δ+1973. S-Curve: acc-22 sm+1; Grand Prix: acc-625 sm-59 |
| MPC-F1 | Combo best mpcTurnRate + W_CTE=2.0/3.0/2.0 + W_HEAD=0.80/1.00/0.80 | 807 | 362 | 789 | 358 | 636 | 312 | 5482 | -38 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix:COLLISION) | Δ-38. S-Curve: acc-46 sm-8; Figure-ish: acc-9 sm+0; Grand Prix: acc-78 sm-44 |
| MPC-F2 | Combo best all params + mpcHorizon=6/7/6 (everything stacked) | 807 | 362 | 158 | 309 | 734 | 357 | 5549 | +29 | ✅ KEEP [Grand Prix] | Δ+29. S-Curve: acc-46 sm-8; Figure-ish: acc-640 sm-49 |
| MPC-F3 | Combo best all params + W_SMOOTH=0.10 (aggressive final push) | 807 | 362 | 0 | 158 | 722 | 355 | 4915 | -634 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-634. S-Curve: acc-46 sm-8; Figure-ish: acc-798 sm-200; Grand Prix: acc-12 sm-2 |

> **Session ended:** 2026-04-16T15:14:36.074122
> **Final rollingBest:** 5549 (gain +5549 vs start 0)
> **Kept:** 11  |  **Tried:** 21
> **S-Curve:**    acc=853 sm=370
> **Figure-ish:** acc=798 sm=358
> **Grand Prix:**  acc=734 sm=357
| MPC-B2 | W_CTE mid — SC=1.50, Fish=2.50, GP=1.50 (stronger correction) | 717 | 365 | 420 | 242 | 645 | 316 | 4290 | -435 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-435. S-Curve: acc-36 sm+8; Figure-ish: acc+68 sm+40; Grand Prix: acc-64 sm-20 |
| MPC-B3 | W_CTE high — SC=2.50, Fish=3.50, GP=2.50 (dominant path-following) | 721 | 332 | 244 | 176 | 656 | 316 | 3952 | -773 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish, Grand Prix) | Δ-773. S-Curve: acc-32 sm-25; Figure-ish: acc-108 sm-26; Grand Prix: acc-53 sm-20 |
| MPC-B2 | W_CTE mid — SC=1.50, Fish=2.50, GP=1.50 (stronger correction) | 717 | 365 | 420 | 242 | 645 | 316 | 4290 | -435 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-435. S-Curve: acc-36 sm+8; Figure-ish: acc+68 sm+40; Grand Prix: acc-64 sm-20 |
| MPC-B3 | W_CTE high — SC=2.50, Fish=3.50, GP=2.50 (dominant path-following) | 721 | 332 | 244 | 176 | 656 | 316 | 3952 | -773 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish, Grand Prix) | Δ-773. S-Curve: acc-32 sm-25; Figure-ish: acc-108 sm-26; Grand Prix: acc-53 sm-20 |
| MPC-C1 | W_HEAD low — SC=0.20, Fish=0.40, GP=0.20 (loose heading alignment) | 751 | 347 | 352 | 202 | 565 | 297 | 3979 | -746 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish, Grand Prix) | Δ-746. S-Curve: acc-2 sm-10; Grand Prix: acc-144 sm-39 |
| MPC-C2 | W_HEAD mid — SC=0.60, Fish=0.80, GP=0.60 (balanced heading) | 793 | 334 | 568 | 316 | 483 | 310 | 5144 | +419 | ✅ KEEP [S-Curve, Figure-ish] | Δ+419. Grand Prix: acc-226 sm-26 |
| MPC-C3 | W_HEAD high — SC=1.20, Fish=1.40, GP=1.20 (dominant heading alignment) | 800 | 363 | 3 | 157 | 714 | 356 | 4904 | -240 | ✅ KEEP [S-Curve, Grand Prix] | Δ-240. Figure-ish: acc-565 sm-159 |
| MPC-D1 | W_SMOOTH low — all tracks=0.10 (aggressive, prioritise path over smoothness) | 817 | 363 | 4 | 156 | 120 | 242 | 3607 | -1297 | ✅ KEEP [S-Curve] | Δ-1297. Figure-ish: acc-564 sm-160; Grand Prix: acc-594 sm-114 |
| MPC-D2 | W_SMOOTH high — all tracks=1.50 (smooth steering, better smooth score) | 799 | 364 | 344 | 203 | 633 | 334 | 4825 | +1218 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+1218. S-Curve: acc-18 sm+1; Figure-ish: acc-224 sm-113; Grand Prix: acc-81 sm-22 |
| MPC-E1 | mpcHorizon medium — SC=5, Fish=6, GP=5 (Fish gets extra foresight) | 758 | 369 | 361 | 193 | 7 | 239 | 3910 | +303 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix:COLLISION) | Δ+303. S-Curve: acc-59 sm+6; Figure-ish: acc-207 sm-123; Grand Prix: acc-707 sm-117 |
| MPC-E2 | mpcHorizon extended — SC=6, Fish=7, GP=6 | 853 | 370 | 0 | 160 | 8 | 251 | 3547 | -60 | ✅ KEEP [S-Curve] | Δ-60. Figure-ish: acc-568 sm-156; Grand Prix: acc-706 sm-105 |
| MPC-E3 | mpcHorizon max — SC=7, Fish=8, GP=7 (maximum foresight for all tracks) | 831 | 371 | 798 | 358 | 89 | 297 | 5520 | +1973 | ✅ KEEP [Figure-ish] | Δ+1973. S-Curve: acc-22 sm+1; Grand Prix: acc-625 sm-59 |
| MPC-F1 | Combo best mpcTurnRate + W_CTE=2.0/3.0/2.0 + W_HEAD=0.80/1.00/0.80 | 807 | 362 | 789 | 358 | 636 | 312 | 5482 | -38 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix:COLLISION) | Δ-38. S-Curve: acc-46 sm-8; Figure-ish: acc-9 sm+0; Grand Prix: acc-78 sm-44 |
| MPC-F2 | Combo best all params + mpcHorizon=6/7/6 (everything stacked) | 807 | 362 | 158 | 309 | 734 | 357 | 5549 | +29 | ✅ KEEP [Grand Prix] | Δ+29. S-Curve: acc-46 sm-8; Figure-ish: acc-640 sm-49 |
| MPC-F3 | Combo best all params + W_SMOOTH=0.10 (aggressive final push) | 807 | 362 | 0 | 158 | 722 | 355 | 4915 | -634 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-634. S-Curve: acc-46 sm-8; Figure-ish: acc-798 sm-200; Grand Prix: acc-12 sm-2 |

> **Session ended:** 2026-04-16T15:46:25.323026
> **Final rollingBest:** 5549 (gain +824 vs start 4725)
> **Kept:** 6  |  **Tried:** 21
> **S-Curve:**    acc=853 sm=370
> **Figure-ish:** acc=798 sm=358
> **Grand Prix:**  acc=734 sm=357
| MPC-G1 | W_SMOOTH high — SC=0.80 Fish=1.00 GP=0.80 (smooth score focus) | 785 | 372 | 0 | 160 | 686 | 359 | 4873 | -676 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-676. S-Curve: acc-68 sm+2; Figure-ish: acc-798 sm-198; Grand Prix: acc-48 sm+2 |
| MPC-G2 | W_SMOOTH very high — SC=1.20 Fish=1.50 GP=1.20 | 809 | 372 | 90 | 317 | 776 | 359 | 5545 | -4 | ✅ KEEP [Grand Prix] | Δ-4. S-Curve: acc-44 sm+2; Figure-ish: acc-708 sm-41 |
| MPC-G3 | W_SMOOTH moderate — SC=0.40 Fish=0.60 GP=0.40 (light smooth, balance point) | 775 | 372 | 770 | 363 | 582 | 358 | 6520 | +975 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ+975. S-Curve: acc-78 sm+2; Figure-ish: acc-28 sm+5; Grand Prix: acc-194 sm-1 |
| MPC-H1 | Fish horizon short — SC=6 Fish=5 GP=6 (Fish less lookahead at bowtie) | 853 | 370 | 337 | 195 | 776 | 359 | 5479 | -66 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-66. Figure-ish: acc-461 sm-163 |
| MPC-H2 | Fish horizon shorter — SC=5 Fish=4 GP=5 | 758 | 369 | 568 | 316 | 227 | 288 | 4224 | -1321 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix:COLLISION) | Δ-1321. S-Curve: acc-95 sm-1; Figure-ish: acc-230 sm-42; Grand Prix: acc-549 sm-71 |
| MPC-H3 | Fish horizon minimal — SC=4 Fish=3 GP=4 (minimal lookahead) | 817 | 363 | 350 | 202 | 277 | 227 | 4178 | -1367 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-1367. S-Curve: acc-36 sm-7; Figure-ish: acc-448 sm-156; Grand Prix: acc-499 sm-132 |
| MPC-I1 | mpcCandidates=11 all tracks (finer steering granularity) | 825 | 363 | 0 | 163 | 18 | 250 | 3524 | -2021 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-2021. S-Curve: acc-28 sm-7; Figure-ish: acc-798 sm-195; Grand Prix: acc-758 sm-109 |
| MPC-I2 | mpcCandidates=13 Fish only — most complex track gets more options | 825 | 363 | 0 | 157 | 18 | 250 | 3518 | -2027 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-2027. S-Curve: acc-28 sm-7; Figure-ish: acc-798 sm-201; Grand Prix: acc-758 sm-109 |
| MPC-J1 | W_DISCOUNT=1.00 all tracks (no decay, equal weight all horizon steps) | 848 | 370 | 714 | 358 | 779 | 360 | 6729 | +1184 | ✅ KEEP [Grand Prix] | Δ+1184. S-Curve: acc-5 sm+0; Figure-ish: acc-84 sm+0 |
| MPC-J2 | W_DISCOUNT tight — SC=0.95 Fish=0.85 GP=0.95 (Fish near-future focused) | 853 | 370 | 94 | 316 | 776 | 359 | 5590 | -1139 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-1139. Figure-ish: acc-704 sm-42; Grand Prix: acc-3 sm-1 |
| MPC-K1 | Smooth combo — SC: W_SMOOTH=0.80/cand=11 | Fish: W_SMOOTH=1.0/horizon=5/cand=11 | GP: W_SMOOTH=0.80/cand=11 | 836 | 363 | 0 | 118 | 17 | 250 | 3411 | -3318 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-3318. S-Curve: acc-17 sm-7; Figure-ish: acc-798 sm-240; Grand Prix: acc-762 sm-110 |
| MPC-K2 | Full combo — W_SMOOTH + best horizon + cand=11 + W_DISCOUNT=0.95 all tracks | 836 | 363 | 0 | 118 | 17 | 249 | 3410 | -3319 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-3319. S-Curve: acc-17 sm-7; Figure-ish: acc-798 sm-240; Grand Prix: acc-762 sm-111 |

> **Session ended:** 2026-04-16T16:48:10.868744
> **Final rollingBest:** 6729 (gain +1180 vs start 5549)
> **Kept:** 2  |  **Tried:** 33
> **S-Curve:**    acc=853 sm=370
> **Figure-ish:** acc=798 sm=358
> **Grand Prix:**  acc=779 sm=360
| MPC-L1 | W_SMOOTH=0.20 all tracks (just above previous 0.10 baseline) | 753 | 371 | 747 | 360 | 772 | 355 | 6658 | -71 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-71. S-Curve: acc-100 sm+1; Figure-ish: acc-51 sm+2; Grand Prix: acc-7 sm-5 |
| MPC-L2 | W_SMOOTH=0.30 all tracks | 775 | 372 | 0 | 0 | 0 | 0 | 2247 | -4482 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix:COLLISION) | Δ-4482. S-Curve: acc-78 sm+2; Figure-ish: acc-798 sm-358; Grand Prix: acc-779 sm-360 |
| MPC-L3 | W_SMOOTH asymmetric — SC=0.20 Fish=0.40 GP=0.20 (Fish gets more smoothing) | 753 | 371 | 774 | 355 | 772 | 355 | 6680 | -49 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-49. S-Curve: acc-100 sm+1; Figure-ish: acc-24 sm-3; Grand Prix: acc-7 sm-5 |
| MPC-L4 | W_SMOOTH asymmetric heavy — SC=0.50 Fish=0.80 GP=0.50 | 810 | 372 | 0 | 161 | 9 | 251 | 3508 | -3221 | ❌ REJECT ALL (S-Curve, Figure-ish:COLLISION, Grand Prix) | Δ-3221. S-Curve: acc-43 sm+2; Figure-ish: acc-798 sm-197; Grand Prix: acc-770 sm-109 |
| MPC-L3 | W_SMOOTH asymmetric — SC=0.20 Fish=0.40 GP=0.20 (Fish gets more smoothing) | 0 | 0 | 0 | 0 | 772 | 355 | 2227 | -4502 | ❌ REJECT ALL (S-Curve:COLLISION, Figure-ish:COLLISION, Grand Prix) | Δ-4502. S-Curve: acc-853 sm-370; Figure-ish: acc-798 sm-358; Grand Prix: acc-7 sm-5 |
| MPC-M1 | W_CTE SC higher — SC=1.00 Fish=1.00 GP=2.00 (SC more path-stiff, Fish adds CTE) | 805 | 370 | 798 | 358 | 9 | 251 | 5285 | -1444 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-1444. S-Curve: acc-48 sm+0; Grand Prix: acc-770 sm-109 |
| MPC-M2 | W_CTE balanced — SC=1.50 Fish=1.50 GP=2.50 | 812 | 305 | 88 | 314 | 735 | 358 | 5434 | -1295 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-1295. S-Curve: acc-41 sm-65; Figure-ish: acc-710 sm-44; Grand Prix: acc-44 sm-2 |
| MPC-N1 | mpcTurnRate fine — SC=0.75 Fish=0.40 GP=0.50 (slightly lower all) | 796 | 369 | 761 | 354 | 703 | 358 | 6641 | -88 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix) | Δ-88. S-Curve: acc-57 sm-1; Figure-ish: acc-37 sm-4; Grand Prix: acc-76 sm-2 |
| MPC-N2 | mpcTurnRate fine — SC=0.85 Fish=0.50 GP=0.60 (slightly higher all) | 802 | 338 | 769 | 364 | 7 | 255 | 5229 | -1500 | ❌ REJECT ALL (S-Curve, Figure-ish, Grand Prix:COLLISION) | Δ-1500. S-Curve: acc-51 sm-32; Figure-ish: acc-29 sm+6; Grand Prix: acc-772 sm-105 |
