# Ottopia Autoresearch — Experiment Log
> Append-only. Never delete rows. Add new experiments at the bottom.

## Session 1 — 2026-04-05
**Starting score:** 6891 | **Ending score:** 6950 (+59)

### Experiment Table

| # | Change | S-Curve | Figure-ish | Grand Prix | Total | Δ | Decision |
|---|--------|---------|------------|------------|-------|---|----------|
| 0 | **Baseline** | 2296 (842+354) | 2290 (843+347) | 2305 (855+350) | 6891 | — | BASELINE |
| H1 | maxSteerStep: 0.07→0.05 | — | — | — | 6729 | -162 | ❌ REJECT — rate limiter is load-bearing |
| H2 | betaHeading: 0.3→0.4 | — | — | — | 6859 | -32 | ❌ REJECT — lag hurts accuracy |
| H3 | kCT: 0.60→0.70 | — | — | — | 6889 | -2 | ❌ REJECT — noise |
| H4 | throttleAlpha: 0.30→0.45 | — | — | — | 6900 | +9 | ✅ KEEP |
| H5 | lookaheadMax: 4.5→6.0 | — | — | — | 6900 | 0 | ➖ NEUTRAL — param not binding |
| H6 | alphaOffset: 0.085→-0.05 (on H4) | — | — | — | 6931 | +40 | ✅ KEEP |
| H7 | alphaOffset: -0.05→-0.10 (on H4+H6) | — | — | — | 6940 | +49 | ✅ KEEP |
| H8 | alphaOffset: -0.10→-0.15 | — | — | — | 6898 | +7 | ❌ REJECT vs H7 — accuracy crashed |
| H9 | alphaOffset: -0.10→-0.12 | — | — | — | 6907 | +16 | ❌ REJECT vs H7 — not better enough |
| H10 | throttleAlpha: 0.45→0.60 + alphaOffset -0.10 | 2334 (872+362) | 2300 (839+361) | 2316 (853+363) | **6950** | **+59** | ✅ **KEEP BEST** |
| H11 | throttleAlpha: 0.60→0.75 | — | — | — | 6944 | -6 | ❌ REJECT vs H10 |
| H12 | betaPos: 0.2→0.30 | — | — | — | 6902 | -48 | ❌ REJECT — noisy position estimate |
| H13 | kTurnSlow: 0.5→0.65 | — | — | — | 6907 | -43 | ❌ REJECT |
| H14 | lookaheadMin: 1.5→1.2 | — | — | — | 6950 | 0 | ➖ NEUTRAL — not binding |
| H15 | kH: 1.70→1.85 | — | — | — | 6892 | -58 | ❌ REJECT — oscillation |
| H16 | steeringScale: 0.62→0.55 | — | — | — | 6951 | +1 | ❌ REJECT — noise only |
| H17 | code: 2nd EMA after rate-limiter (steerOutAlpha=0.70) | — | — | — | 6033 | -858 | 🚨 CRASH — collision on Grand Prix |

### Session 1 Summary
- CFG tuning largely exhausted after 17 experiments
- Sweet spot found: `throttleAlpha=0.60`, `alphaOffset=-0.10` (steering EMA alpha = 0.25)
- Both lookahead bounds (min and max) confirmed non-binding
- Code-level changes (2nd EMA) are high risk — one caused collision
- Remaining gap: **~250 pts** (Accuracy: ~136, Smoothness: ~114)
- Figure-ish has largest accuracy gap (61 pts)

---
<!-- Add Session 2 experiments below this line -->
