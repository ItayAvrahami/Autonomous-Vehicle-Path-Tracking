# Ottopia Controller Code Upgrades — Technical Specification

> **Version:** 2.0  
> **Date:** 2026-04-15  
> **Status:** APPROVED FOR IMPLEMENTATION

---

## 1. Problem Statement

### 1.1 Current State

**Baseline Performance:**
- Score: 7040/7200 (97.8%)
- Gap: 160 points (84 pts accuracy + 76 pts smoothness)
- Architecture: Pure Pursuit with PD feedback control
- Status: Parameter tuning exhausted (165 experiments completed)

**Technical Baseline:**
- Controller: `agent_controller_test.js`
- Control loop: 30 Hz
- Steering: `steer = kH·headingError + kPH·d(headingError)/dt`
- Throttle: `vDesired = vMax·(1 - kTurnSlow·|headingError|²)`
- Tracks: S-Curve (Track 0), Figure-ish (Track 1), Grand Prix (Track 2)

**Root Cause of Performance Ceiling:**
The PD controller is **structurally limited** — it reacts to errors rather than predicting them. Despite exhaustive parameter tuning across 165 experiments, the controller cannot anticipate path geometry (curves, obstacles) and relies purely on feedback from developed errors.

### 1.2 Objective

Test **3 alternative control architectures** to close the 160-point gap and achieve maximum score.

**Hypothesis:** Code-level architectural changes (predictive control) can break the reactive control ceiling where parameter tuning alone cannot.

---

## 2. Scope

### 2.1 In Scope

**Architectural Testing:**
- Architecture 2: PID+FF Control (Integral + Feedforward)
- Architecture 3: Simplified MPC (Sampling-based Model Predictive Control)
- Architecture 4: Hybrid MPC+PIDFF (Synergistic combination)

**Implementation:**
- Create 3 new controller files (separate implementations, not merged)
- Preserve API contract (exports: `computeLookaheadPoint`, `computeControl`)
- Preserve collision-free performance
- Leverage existing per-track CFG system
- Reuse validated baseline parameters where applicable

**Testing:**
- Sanity validation (baseline equivalence)
- Smoke tests (5 per architecture)
- Full tuning experiments (50-100 per architecture)
- Automated overnight execution
- Results analysis and winner selection

### 2.2 Out of Scope

- Changes to baseline controller (`agent_controller_test.js`) — preserve as-is for comparison
- Multi-file architectures — must remain single-file browser-injectable
- External libraries or solvers — browser JS only
- Full convex optimization MPC — computational complexity too high for browser
- Training/learning approaches — must be rule-based control
- Simulator modifications — work within existing API

### 2.3 Constraints

**HARD CONSTRAINTS (Non-Negotiable):**

1. **API Contract Preservation:**
   ```javascript
   export function computeLookaheadPoint(path, pose, lookaheadDist)
   export function computeControl(pose, targetPoint, params, obstacles)
   ```
   These exports must remain unchanged (simulator dependency).

2. **Single-File Architecture:**
   - Controller must be browser-injectable (one `.js` file)
   - No external dependencies or imports
   - Pure JavaScript (ES6+)

3. **Collision-Free Requirement:**
   - Zero collisions across all experiments
   - Collision detection logic must remain functional
   - Score penalty: -600 points per collision (unacceptable)

4. **Zero Regression Floor:**
   - All new implementations must score ≥ 7030 with baseline parameters
   - (Allow ±10 pts variance, but 7040 is the target floor)

5. **Progress & Bonus Preservation:**
   - Progress component (700 pts) must stay maxed
   - Bonus component (400 pts) must stay maxed
   - These are non-negotiable baselines

**SOFT CONSTRAINTS (Preferred):**

1. **Per-Track CFG System:**
   - Reuse existing `CFG_TRACK_OVERRIDES` structure
   - Maintain track detection logic (isLoop8, etc.)

2. **Parameter Reuse:**
   - Leverage validated parameters from 165 baseline experiments
   - Lock known-failure parameters (documented in lessons.md)

3. **Computational Performance:**
   - Controller must run at 30 Hz without lag
   - Sampling-based MPC: <5ms overhead target

---

## 3. Success Criteria

### 3.1 Primary Goal

**Perfect Score:** 7200/7200 on at least one architecture

### 3.2 Acceptance Criteria

**Minimum Requirements (All Must Pass):**

| Criterion | Target | Validation Method |
|-----------|--------|-------------------|
| Baseline Equivalence | ≥7030 with all new features OFF | Smoke test run |
| Collision-Free | Zero collisions across all experiments | Auto-check in runner script |
| API Compatibility | Exports callable by simulator | Manual verification |
| No JS Errors | Zero console errors during runs | Browser console check |
| Progress Maintained | 700/700 on all tracks | Score component analysis |
| Bonus Maintained | 400/400 on all tracks | Score component analysis |

**Performance Tiers:**

| Tier | Score | Status | Interpretation |
|------|-------|--------|----------------|
| 🏆 Perfect | 7200 | Success | Primary goal achieved |
| ✅ Strong | 7150-7199 | Success | Fallback goal achieved |
| ⚠️ Marginal | 7100-7149 | Partial | Some improvement, but may not justify complexity |
| ❌ Regression | 7040-7099 | Fail | Minimal or no improvement |
| 🛑 Hard Fail | <7040 | Reject | Violates zero-regression floor |

**Winner Selection Criteria (In Priority Order):**

1. **Highest score** (primary tiebreaker)
2. **Collision-free** (disqualify if ANY collisions)
3. **Simplicity** (if scores within ±10 pts, prefer simpler architecture)
4. **Robustness** (if tied, prefer architecture with lower variance across runs)

### 3.3 Measurement & Validation

**Score Components (How 7200 is Calculated):**
```
Total = Accuracy + Smoothness + Progress + Bonus - Collision Penalty
      = (varies) + (varies) + 700 + 400 - (600 × num_collisions)
```

**Variance Handling:**
- Known variance: ±5-10 pts per run (simulator non-determinism)
- Comparison method: Best score across all experiments
- Confidence threshold: Score improvements ≥15 pts considered significant

**Validation Process:**

1. **Sanity Check (Per Architecture):**
   - Run with all new features disabled (default CFG)
   - Expected: ~7040 ± 10 pts
   - If fails: Debug before proceeding

2. **Smoke Tests (5 Per Architecture):**
   - Quick validation of feature toggles
   - Runtime: ~5-10 min per architecture
   - Expected: Gradual improvement or stability

3. **Full Tuning (50-100 Per Architecture):**
   - Systematic parameter sweeps
   - Runtime: ~1.5-2 hours per architecture
   - Expected: Convergence to optimal parameters

4. **Winner Comparison:**
   - Compare best scores across architectures
   - Validate collision-free status
   - Document final architecture choice

---

## 4. Assumptions

### 4.1 Technical Assumptions

1. **Simulator Determinism:**
   - Assumption: Simulator has ±5-10 pt variance per run
   - Risk: If variance is higher, harder to measure improvements
   - Mitigation: Use best score across multiple runs

2. **Computational Budget:**
   - Assumption: Browser JS can handle MPC (28 simulations/tick) at 30 Hz
   - Risk: MPC could cause lag, dropping frames
   - Mitigation: Measure performance during smoke tests, fallback to PID+FF if slow

3. **Parameter Independence:**
   - Assumption: New control parameters can be tuned somewhat independently
   - Risk: High coupling could require exhaustive grid search
   - Mitigation: Use staged tuning (one feature at a time, then combinations)

4. **Architecture Ceilings:**
   - PID+FF ceiling: 7100-7150 (estimated based on control theory)
   - MPC ceiling: 7150-7200 (estimated based on predictive capability)
   - Hybrid ceiling: 7150-7200 (estimated based on synergy)
   - **Note:** These are hypotheses, not guarantees

### 4.2 Schedule Assumptions

1. **Implementation Time:**
   - Assumption: 3 parallel agents can implement 3 architectures in 2-3 hours
   - Risk: Unforeseen bugs or complexity could extend timeline

2. **Experiment Time:**
   - Assumption: ~60-90 sec per experiment (30 sec/track × 3 tracks + overhead)
   - Total: 200-300 experiments × 90 sec ≈ 5-7.5 hours (fits overnight window)

3. **Automation Reliability:**
   - Assumption: `rerun_fgp.py` structure is robust and reusable
   - Risk: Browser automation flakiness could cause failures
   - Mitigation: Retry logic, headless Chromium stability improvements

### 4.3 Data Leverage Assumptions

1. **Baseline Insights Transferable:**
   - Assumption: Locked parameters from PD tuning (obstacles, lookahead) apply to new architectures
   - Risk: New architectures might need different obstacle/lookahead tuning
   - Mitigation: Lock only critical safety params, allow flexibility elsewhere

2. **Per-Track Patterns Stable:**
   - Assumption: Track-specific behaviors (kH, kPH) from baseline inform new architectures
   - Risk: PID+FF/MPC might need completely different per-track tuning
   - Mitigation: Start with baseline per-track values, adjust iteratively

---

## 5. Open Questions

### 5.1 Unresolved Technical Questions

1. **MPC Performance Risk:**
   - Q: Will sampling-based MPC (28 sims/tick) run at 30 Hz without lag in browser?
   - Resolution Strategy: Measure during smoke tests, reduce horizon/candidates if slow
   - Fallback: Skip MPC if performance unacceptable

2. **Hybrid Synergy vs. Complexity:**
   - Q: Does hybrid actually outperform standalone MPC, or just add parameter explosion?
   - Resolution Strategy: Compare final scores; if hybrid ≤ MPC + 10 pts, not worth complexity
   - Decision Gate: After Architecture 2 & 3 results available

3. **kH/kPH Retuning Necessity:**
   - Q: Do kH, kPH need full retuning for PID+FF, or can we use baseline × 0.7-0.8 scaling?
   - Resolution Strategy: Test both approaches in experiments
   - Impact: Could save 10-20 experiments if scaling works

4. **Curvature Estimation Method:**
   - Q: 3-point vs. 5-point finite difference for curvature? Or analytic from path spline?
   - Resolution Strategy: Implement 3-point first (simpler), upgrade to 5-point if noisy
   - Risk: Noisy curvature could destabilize FF term

5. **Experiment Ordering:**
   - Q: Run all 3 architectures in parallel, or sequential (learn from earlier results)?
   - Resolution Strategy: Parallel for speed, but Hybrid waits for Arch 2+3 results
   - Trade-off: Parallel saves time, sequential allows learning transfer

### 5.2 Scope Boundary Questions

1. **Architecture 4 Inclusion:**
   - Q: Is Hybrid worth the extra complexity, or should we stick to 3 architectures (PD, PID+FF, MPC)?
   - Current Decision: Include Hybrid, but make it optional if time-constrained
   - Rationale: Potential for best score, but can be skipped if Phase 4 budget exhausted

2. **Experiment Volume:**
   - Q: 50-100 experiments per architecture sufficient, or need more?
   - Current Decision: Start with 50-70, expand to 100 if not converging
   - Trade-off: More experiments = better tuning, but longer runtime

---

## 6. Dependencies

### 6.1 Prerequisites

**Required Before Implementation:**
- ✅ Baseline controller (`agent_controller_test.js`) — exists
- ✅ Automated runner (`rerun_fgp.py`) — exists, needs experiment batch updates
- ✅ 165 baseline experiments — complete, documented in context.md/lessons.md
- ✅ Collision detection fix — complete (Overnight 2.0)

**Required During Implementation:**
- Parallel task agents (3) for simultaneous architecture implementation
- File paths for new controllers: `agent_controller_pidff.js`, `agent_controller_mpc.js`, `agent_controller_hybrid.js`

### 6.2 External Dependencies

**None** — All work is self-contained within existing codebase and automation.

---

## 7. Risks

**NOTE:** Detailed risk analysis and mitigations are documented in `plan.md`.

**Critical Risks (Could Block Success):**

1. **MPC Performance Unacceptable:**
   - Impact: Cannot use MPC architecture
   - Mitigation: Fallback to PID+FF only

2. **No Architecture Beats Baseline:**
   - Impact: Wasted effort, stay at 7040
   - Mitigation: Smoke tests provide early warning, can abort if all fail

3. **Collision Regressions:**
   - Impact: Score drops catastrophically (-600/collision)
   - Mitigation: Lock obstacle params, validate collision detection in sanity checks

---

## 8. Approval & Sign-Off

**Specification Status:** APPROVED

**Next Step:** Proceed to `plan.md` for technical design and execution strategy.

**Decision Authority:** User retains final decision on:
- Which architectures to implement (all 3, or subset)
- Experiment volume per architecture
- Winner selection criteria (if tie or close scores)

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-04-15 | AI Team | Initial merged spec (all upgrades combined) |
| 2.0 | 2026-04-15 | AI Team | Reorganized into Spec Kit format |

**Related Documents:**
- `plan.md` — Technical design and execution plan
- `tasks.md` — Implementation task breakdown
- `context.md` — Baseline performance and history
- `lessons.md` — Locked parameters and failure patterns
