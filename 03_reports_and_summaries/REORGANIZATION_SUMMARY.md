# Ottopia Spec Kit Reorganization — Summary

**Date:** 2026-04-15  
**Status:** ✅ COMPLETE

---

## What Changed

The original `spec.md` (887 lines, mixed content) has been reorganized into **3 clean Spec Kit-style documents**:

### 1. `spec.md` (253 lines, 13 KB) — **WHAT** we're solving

**Purpose:** Problem definition, constraints, and success criteria

**Contains:**
- Problem statement (baseline: 7040/7200, 160-point gap)
- Scope (in-scope: 3 new architectures, out-of-scope: multi-file, external libs)
- Hard constraints (API contract, single-file, collision-free, zero regression)
- Success criteria (primary: 7200, fallback: 7150, floor: 7040)
- Assumptions (simulator variance, computational budget, parameter independence)
- Open questions (MPC performance, hybrid value, experiment ordering)
- Dependencies & risks (high-level only, details in plan.md)

**What was removed:** Technical design, formulas, implementation details, experiment design, execution phases → moved to `plan.md` and `tasks.md`

---

### 2. `plan.md` (586 lines, 24 KB) — **HOW** we're solving it

**Purpose:** Technical approach and execution strategy

**Contains:**
- Why architectural change (reactive vs. predictive control)
- Architecture overview (PD baseline, PID+FF, MPC, Hybrid)
- Detailed technical design:
  - PID+FF: Control flow, CFG params, steering formula, curvature estimation
  - MPC: Sampling algorithm, cost function, bicycle model, computational analysis
  - Hybrid: Synergistic combination, FF-centered sampling, reduced search space
- Data leverage strategy:
  - Locked parameters from lessons.md
  - Per-track baseline values
  - Failure patterns to avoid
- 5-phase execution plan:
  - Phase 1: Parallel implementation (2-3h)
  - Phase 2: Sanity check (30min)
  - Phase 3: Experiment design (1-2h)
  - Phase 4: Overnight execution (4-6h)
  - Phase 5: Analysis & winner selection (30min)
- Risk analysis & mitigation (detailed table)
- Rollback plan (4 scenarios)

**What was removed:** Executable task breakdowns → moved to `tasks.md`

---

### 3. `tasks.md` (460 lines, 18 KB) — **WHAT EXACTLY** to do

**Purpose:** Concrete, actionable implementation steps

**Contains:**
- **Phase 1 Tasks (3 parallel workstreams):**
  - Workstream A: PID+FF implementation (8 tasks: setup, CFG params, state vars, curvature estimation, steering, lookahead, throttle, validation)
  - Workstream B: MPC implementation (8 tasks: setup, CFG params, bicycle model, cost function, MPC optimization, mode switch, validation)
  - Workstream C: Hybrid implementation (7 tasks: setup, merge params, helper functions, hybrid steering, validation)
  - Manager coordination (3 tasks: monitor, API consistency, code review)

- **Phase 2 Tasks (Validation):**
  - V1-V5: Baseline equivalence, API validation, collision check, no JS errors, progress/bonus verification
  - Decision gate: All must pass before Phase 3

- **Phase 3 Tasks (Experiment Design):**
  - E1-E7: Review baseline data, extract locked params, design PID+FF/MPC/Hybrid experiments, create master script, update runner

- **Phase 4 Tasks (Execution):**
  - R1-R4: Pre-flight check, run experiments, monitoring, completion

- **Phase 5 Tasks (Analysis):**
  - A1-A6: Collect results, create comparison table, apply decision criteria, validate winner, document, submit

- **Rollback Tasks:**
  - RB1-RB4: Scenarios for validation failure, collision regressions, baseline non-improvement

**What was removed:** Nothing — this is all new, extracted from execution sections in old spec.

---

## Key Improvements

### ✅ Clean Separation of Concerns

| Old Spec | New Spec Kit |
|----------|--------------|
| Everything mixed in 1 file | 3 focused documents |
| Problem + design + tasks blurred | Clear: WHAT / HOW / DO |
| Hard to find info | Easy navigation |
| Hard to update | Update only relevant doc |

### ✅ Preserved All Important Data

**Nothing was lost:**
- ✅ All 4 architecture designs (PD, PID+FF, MPC, Hybrid)
- ✅ All formulas (steering, curvature, cost function)
- ✅ All CFG parameters
- ✅ All implementation requirements
- ✅ All experiment volume estimates (155-215 total)
- ✅ All risk analysis
- ✅ All rollback procedures
- ✅ All locked parameters from baseline
- ✅ All success criteria and acceptance tests
- ✅ All open questions

**What changed:** Organization, not content.

### ✅ Fixed Inconsistencies

**Resolved:**
- Clarified scope: 3 NEW architectures (PID+FF, MPC, Hybrid) + 1 baseline (PD) = 4 total architectures tested
- Separated "expected ceilings" (hypotheses) from "success criteria" (requirements)
- Distinguished hard constraints (API contract, collision-free) from soft constraints (per-track CFG)
- Moved technical risks to plan.md (detailed) vs. spec.md (summary only)

### ✅ Improved Actionability

**tasks.md is now:**
- Checkbox-based (easy to track progress)
- Ordered by phase (clear execution sequence)
- Grouped by workstream (parallel execution visible)
- File-path specific (`agent_controller_pidff.js`, not "new file")
- Code-snippet ready (copy-paste CFG params)

---

## Document Relationships

```
spec.md (WHAT)
    ↓ defines requirements
plan.md (HOW)
    ↓ breaks down into tasks
tasks.md (DO)
    ↓ execute & track
results.md (OUTCOME)
```

**Workflow:**
1. Read `spec.md` → Understand problem, constraints, success criteria
2. Read `plan.md` → Understand technical approach, architecture choices, execution strategy
3. Execute `tasks.md` → Implement, validate, experiment, analyze
4. Document results → Create `final_results.md` with winner

---

## Migration Notes

**Old spec.md preserved as:** `spec_v2_backup.md` (30.2 KB)

**If you need to reference old content:**
- Original version is backed up
- All content was migrated (nothing deleted)
- Section mapping:
  - Old Section 1 (Executive Summary) → `spec.md` Section 1-2
  - Old Section 2 (Execution Plan) → `plan.md` Section 5 + `tasks.md` all phases
  - Old Section 3 (Technical Background) → `plan.md` Section 2.1
  - Old Section 4 (Architecture Specs) → `plan.md` Section 3
  - Old Section 5 (Leveraging Data) → `plan.md` Section 4
  - Old Section 6 (Risk Analysis) → `plan.md` Section 6
  - Old Section 7-12 → Distributed across `spec.md` and `plan.md`

---

## Next Steps

**You can now:**

1. **Review spec.md** — Confirm problem definition, constraints, success criteria
2. **Review plan.md** — Validate technical approach, architecture designs
3. **Review tasks.md** — Check task breakdown, execution order

**When ready to start:**

```
Execute Phase 1: Parallel Implementation
→ Launch 3 task agents (Workstreams A, B, C)
→ Manager coordinates and tracks progress
```

**Status:** ✅ READY TO EXECUTE

---

## File Summary

| File | Lines | Size | Purpose |
|------|-------|------|---------|
| spec.md | 253 | 13 KB | Problem definition |
| plan.md | 586 | 24 KB | Technical design & strategy |
| tasks.md | 460 | 18 KB | Implementation checklist |
| **TOTAL** | **1,299** | **56 KB** | **Complete Spec Kit** |

**Original spec.md:** 887 lines, 30 KB (now backed up as `spec_v2_backup.md`)

**Net change:** +412 lines (better organization, explicit tasks, preserved all content)

---

## Verification Checklist

- [x] spec.md created (problem definition only)
- [x] plan.md created (technical design & execution)
- [x] tasks.md created (implementation checklist)
- [x] Old spec backed up (spec_v2_backup.md)
- [x] All content preserved (nothing deleted)
- [x] Inconsistencies resolved (scope, constraints, risks)
- [x] Documents cross-reference each other
- [x] Ready for execution

**Status:** ✅ COMPLETE — Spec Kit reorganization successful!
