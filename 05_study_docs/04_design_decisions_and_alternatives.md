# 04 — Design Decisions and Alternatives

> **Purpose:** Document every significant design decision — what was chosen, what was rejected,
> why, and what the tradeoffs are. Be able to defend every row in the summary table in 30 seconds.

---

## Decision Index

| Rank | ID | Decision | Chosen option | Impact |
|------|----|----------|--------------|--------|
| 1 | DEC-01 | Control law architecture | Pure pursuit + PD (not MPC) | 🔴 High |
| 2 | DEC-02 | Configuration strategy | Per-track CFG with deep merge | 🔴 High |
| 3 | DEC-03 | Signal chain ordering | EMA before rate limiter | 🔴 High |
| 4 | DEC-04 | Parameter search strategy | Hill-climbing (one-at-a-time) | 🔴 High |
| 5 | DEC-05 | Track classifier | Geometry heuristics (pathIsLoop + isLoop8) | 🟡 Medium |
| 6 | DEC-06 | Obstacle bypass conservatism | Frozen safety floors, no further tightening | 🟡 Medium |
| 7 | DEC-07 | Lookahead adaptation | Speed-linear only (no curvature term) | 🟡 Medium |

---

## DEC-01: Control Law Architecture — Pure Pursuit + PD vs. MPC

### Problem Being Solved

The robot must track a reference path on 3 geometrically different tracks with noisy pose inputs.
The control law must produce accurate and smooth steering commands in real time inside a browser
simulator, with no access to the simulator's internal physics model.

### Options Considered

| Option | Description | Key advantage | Key disadvantage |
|--------|-------------|--------------|-----------------|
| **A (chosen)** | Pure pursuit reference + PD steering law | Interpretable, fast, no model required, debuggable | No formal optimality; single-tick horizon |
| B | MPC (model predictive control) | Theoretically optimal over a horizon; can anticipate curves | Requires dynamics model (unavailable); hard to tune with noisy inputs; `agent_controller_mpc.js` was built but not submitted |
| C | Stanley controller | Standard for path tracking on vehicles | Requires velocity normalization at low speeds; less natural for fixed-timestep browser sim |
| D | Pure PID on cross-track error only | Simple, one parameter per term | Does not handle heading error explicitly; oscillatory on curves |

### Chosen Option

**Option A — Pure pursuit + PD**

"Pure pursuit was chosen because it handles curved paths geometrically without requiring a dynamics
model, while PD damping prevents oscillation. MPC was prototyped but not submitted — it requires
a dynamics model that is unavailable in this simulator environment."

### Why It Was Selected

Pure pursuit's lookahead geometry implicitly encodes the path curvature in the target direction
without needing an explicit curvature signal. The heading error computed by pure pursuit is a
geometrically correct steering reference on curves, unlike a simple cross-track error.
The PD term prevents the heading error from overshooting on fast maneuvers.
Both are deterministic, interpretable, and tunable with a small number of parameters.
MPC was prototyped (`agent_controller_mpc.js`) but not tuned or submitted — it requires a
vehicle dynamics model (wheelbase, max steering rate, response latency) that was not directly
observable from the simulator API.

### Tradeoffs Accepted

| Gained | Given up | Size of tradeoff |
|--------|---------|-----------------|
| Full interpretability — every parameter has a known effect | Theoretically optimal multi-step horizon | Unknown — MPC was never tuned to completion |
| Deterministic, safe, debuggable | Adaptive to changing dynamics | Low — dynamics are fixed in this simulator |
| Fast tuning convergence (few parameters) | Global optimality guarantee | Accepted — reached 98.1% without it |

### Risks

| Risk | Likelihood | Severity | Accepted or mitigated? |
|------|-----------|----------|----------------------|
| MPC would have scored higher if tuned | 🟡 Medium | 🟡 Medium | Accepted — 7060/7200 gap is only 140 pts |
| PD oscillates on very tight curves | 🟡 Medium | 🔴 High | Mitigated — kPH tuned per-track; rate limiter prevents runaway |

### When Another Option Would Have Been Better

If the API had provided the vehicle's dynamics model (wheelbase, steering response latency),
MPC would have been viable and potentially worth the implementation cost.
If the score gap at the end had been larger (>500 pts), the effort of tuning MPC would have
been more clearly justified.

### What This Reveals About Engineering Judgment

Chosen for practical interpretability over theoretical optimality. In a time-constrained challenge
with noisy inputs and no dynamics model, a well-tuned classical controller with full understanding
of its failure modes is more reliable than a theoretically superior controller that cannot be safely debugged.

---

## DEC-02: Configuration Strategy — Per-Track CFG vs. Universal Tuning

### Problem Being Solved

The 3 tracks have conflicting parameter optima. kH=1.60 is optimal for S-Curve but causes
oscillation on Figure-ish (optimal: 1.25). A single value cannot satisfy all three simultaneously.

### Options Considered

| Option | Description | Key advantage | Key disadvantage |
|--------|-------------|--------------|-----------------|
| **A (chosen)** | Per-track CFG overrides on a universal base; track detected from geometry | Each track runs at its true optimum | More parameters to maintain; requires track classifier |
| B | Universal tuned config (single set of params) | Simple, no classifier needed | Plateau at 6963 — conflicting optima irreconcilable |
| C | Adaptive controller (adjusts params based on measured curvature) | No classifier needed; generalizes | Curvature signal not directly available; proxy curvature gave -141 pts |
| D | Separate controller file per track (switched at load time) | Full independence per track | Not supported by single-file submission format |

### Chosen Option

**Option A — Per-track CFG with deep merge**

"Per-track CFG was chosen because the 3 tracks have conflicting parameter optima that a single
config cannot satisfy. The architecture uses a deep-merge of per-track overrides onto a universal
base config, with the track detected from path geometry."

### Why It Was Selected

After Sessions 1–5 exhausted all single-config tuning directions, the plateau at 6963 was confirmed.
The conflicting optima (kH, kPH, steeringScale all differ by track) made it geometrically impossible
for a single value to be optimal on all three. Per-track CFG added +16 pts immediately
(P3-H1) and enabled +80 additional pts of per-track tuning in subsequent sessions.

### Tradeoffs Accepted

| Gained | Given up | Size |
|--------|---------|------|
| +97 pts over universal config (6963→7060) | Track classifier must be correct — misclassification loses all per-track gains | High leverage — worth the complexity |
| Clean fallback to universal config for unknown tracks | More parameters to maintain | Low — only 3 tracks, parameter count manageable |

### Assumptions Behind the Decision

| Assumption | Evidence | Risk if wrong |
|-----------|---------|--------------|
| Track geometry is stable (same 3 tracks always used) | Problem statement implies fixed track set | Unknown track gets 6963 fallback (97% of max) |
| Track can be classified from path geometry alone | isLoop8 heuristic confirmed for all 3 tracks | Misclassification → wrong CFG → significant regression |

### What This Reveals About Engineering Judgment

Mode-specific specialization is more effective than a universal compromise when operating regimes
are qualitatively different and cannot be reconciled by a single parameter set.

---

## DEC-03: Signal Chain Ordering — EMA Before Rate Limiter

### Problem Being Solved

Both an EMA filter and a rate limiter are applied to the steering output. The EMA smooths gradual
changes; the rate limiter caps abrupt changes. The question is: in which order?

### Options Considered

| Option | Description | Key advantage | Key disadvantage |
|--------|-------------|--------------|-----------------|
| **A (chosen)** | EMA first, then rate limiter | EMA pre-smooths; limiter only caps residual jitter | None — this is the correct order |
| B | Rate limiter first, then EMA | Rate limiter clips raw spikes first | EMA adds lag to already-clipped signal → double delay → collision risk |
| C | EMA only (no rate limiter) | Simpler | No hard cap on steering change → abrupt jumps possible |
| D | Rate limiter only (no EMA) | Hard cap without lag | No smoothing of high-frequency noise |

### Chosen Option

**Option A — EMA before rate limiter**

"EMA comes first because it reduces the steering command toward the previous output, making the
remaining delta small. The rate limiter then caps that small residual. In the wrong order, the
rate limiter clips raw noise spikes and the EMA then adds additional lag — double delay on fast
maneuvers, causing Grand Prix collision (confirmed in experiment H17)."

### Why It Was Selected

Experiment H17 confirmed the wrong order causes a Grand Prix collision — not a marginal score
regression, a hard failure. The correct order was validated across all 3 tracks for the remainder
of the project (150+ experiments without ordering-related collision).

### Risks

| Risk | Status |
|------|--------|
| H17 Grand Prix collision in wrong order | Confirmed — hard failure, not marginal |
| Order is non-obvious — future code changes could reintroduce wrong order | Mitigated by documented architecture rule in lessons.md and context.md |

### What This Reveals About Engineering Judgment

Signal processing pipeline ordering is load-bearing. This is a correctness constraint, not a
tuning preference. Document it as an architecture rule, not a parameter.

---

## DEC-04: Parameter Search Strategy — Hill-Climbing vs. Global Methods

### Problem Being Solved

~30+ tunable parameters exist. Not all can be safely explored — some have hard collision floors.
How to efficiently find the best parameter configuration given this constraint?

### Options Considered

| Option | Description | Key advantage | Key disadvantage |
|--------|-------------|--------------|-----------------|
| **A (chosen)** | One-at-a-time hill-climbing with safety check | Safe; interpretable; efficient near plateau | Local optimum; misses interactions |
| B | Grid search | Covers combinations | Exponential in parameter count; many unsafe regions |
| C | Bayesian optimization | Sample-efficient; models interactions | Proposes unsafe values; requires many initial safe points |
| D | Genetic algorithm | Explores widely | Many unsafe evaluations; noisy fitness with -600 collision penalties |

### Chosen Option

**Option A — One-at-a-time hill-climbing with safety floors**

"Hill-climbing was chosen because many parameters have hard collision floors — any search method
that proposes values below those floors generates -600 penalties that corrupt the score signal.
Hill-climbing stays near known-safe regions and is easy to audit. 369 experiments reached 98.1%,
suggesting the local optimum found is close to the global optimum for this problem structure."

### Why It Was Selected

Safety floors make global optimizers dangerous. A Bayesian optimizer that proposes bypassMinScale=0.40
on Figure-ish generates a -600 penalty that looks like a catastrophic score (6460) — corrupting the
GP model. Hill-climbing from a safe baseline never proposes values more than one small step from
a known-safe configuration.
Additionally, parameter interactions were empirically weak (most gains came from single-parameter
changes). Hill-climbing's inability to exploit interactions was not a significant cost in practice.

### Tradeoffs Accepted

| Gained | Given up |
|--------|---------|
| Safety — never a collision from the search algorithm itself | Global optimality — may miss configurations involving 2+ simultaneous changes |
| Interpretability — each experiment answers a specific question | Speed — could have covered more ground with smarter search |

### What This Reveals About Engineering Judgment

When the cost function has catastrophic discontinuities (cliff edges at safety floors), conservative
local search is more appropriate than aggressive global search. Safety is non-negotiable when
-600 per collision permanently corrupts your evaluation signal.

---

## DEC-05: Track Classifier Algorithm

### Problem Being Solved

Three tracks with different geometry require different parameters. The API provides only the path
array (waypoints), not a track identifier. A classifier must infer the track from geometry alone.

### Options Considered

| Option | Description | Key advantage | Key disadvantage |
|--------|-------------|--------------|-----------------|
| **A (chosen)** | pathIsLoop (closure distance) + isLoop8 (bowtie heuristic) | Minimal computation; robust to the 3 known tracks | Not general — assumes exactly 3 known track types |
| B | Closure distance alone | Simple | Cannot distinguish Figure-ish from Grand Prix (both loop) |
| C | Total path length | Some discriminating power | Brittle — any track length variation breaks it |
| D | Machine learning classifier on path features | General | Overkill for 3 tracks; needs labeled training data |

### Chosen Option

**Option A — pathIsLoop + isLoop8**

"Two geometric heuristics: closure distance classifies loop vs. non-loop tracks; isLoop8 checks
if any non-terminal path segment passes within 2.5m of path[0], which is unique to Figure-ish
(bowtie structure) and absent in Grand Prix (oval)."

### Key Insight

The Figure-ish path is a bowtie of two diamond loops. The diagonal crossing segments physically
pass near the start/end point mid-circuit. Grand Prix is an oval — no mid-circuit segment comes
near the start. This geometric difference is reliable and fast to compute.

### What This Reveals About Engineering Judgment

A minimal, problem-specific classifier based on geometric insight is better than a general-purpose
classifier for a small, fixed set of known categories. Occam's razor in algorithm selection.

---

## DEC-06: Obstacle Bypass Conservatism — Safety Floors

### Problem Being Solved

The obstacle detour parameters (bypassMinScale, safetyMargin, maxLateralFromPath, detourPathBlend)
could theoretically be tightened to produce a smaller detour arc, reducing path deviation and
improving accuracy. Should we attempt to tighten them?

### Options Considered

| Option | Description | Key advantage | Key disadvantage |
|--------|-------------|--------------|-----------------|
| **A (chosen)** | Freeze all bypass params at confirmed-safe values | Zero collision risk from bypass | Sub-optimal detour arcs |
| B | Incremental tightening toward physical minimum | Marginally better accuracy | Each step risks collision; 7 false KEEPs before collision fix showed this is unsafe |
| C | Algorithmic bypass (solve optimal clearance arc) | Optimal clearance | Requires precise obstacle radius knowledge; complex implementation |

### Chosen Option

**Option A — Frozen safety floors**

"Every attempt to reduce bypassMinScale, safetyMargin, or maxLateralFromPath below the confirmed
floors caused a collision (-600). The obstacle geometry defines a physical minimum clearance that
cannot be reduced by parameter tuning. The safety floors are not conservative choices — they are
the empirically discovered physical minimum."

### Safety Floors (hard limits — never cross)

| Parameter | Floor value | Consequence of crossing |
|-----------|------------|------------------------|
| bypassMinScale (F-ish) | 0.65 | 0.50 = COLLISION (Overnight 2.0) |
| maxLateralFromPath | 1.7 m | 1.5 m = COLLISION |
| safetyMargin | 0.40 m | 0.35 m = -59 acc on F-ish |
| detourPathBlend | 0.15 | 0.25/0.35/0.40 all COLLISION or REJECT |

### What This Reveals About Engineering Judgment

Physical constraints cannot be tuned away. When experiments consistently show a hard cliff at
a specific value, that cliff is a physical constraint, not a local minimum. Declare the parameter
frozen and move resources elsewhere.

---

## DEC-07: Lookahead Adaptation — Speed-Linear Only (No Curvature Term)

### Problem Being Solved

Lookahead distance controls tracking tightness. Should it adapt to speed only, or also to
path curvature (reduce lookahead on tight curves to track them more precisely)?

### Options Considered

| Option | Description | Theoretical expectation | Actual result |
|--------|-------------|------------------------|--------------|
| **A (chosen)** | Speed-linear only: `lookaheadEff = 1.2 + 0.20 * speed` | Good on straights, slightly suboptimal on curves | 7060/7200 — worked well |
| B | Curvature-adaptive: shorter lookahead on tight curves | Better curve tracking | kCurv=2.0 → **-141 pts** (opposite direction from theory) |
| C | Curvature-adaptive: longer lookahead on tight curves | Smoother arcs on curves | Not tested — but consistent with pure pursuit geometry |

### Chosen Option

**Option A — Speed-linear only**

"Curvature-adaptive lookahead (shorter on curves) was tested and caused -141 pts — the opposite
of the expected improvement. Pure pursuit geometry requires LONGER lookahead on tight curves to
maintain a smooth arc; shorter lookahead causes the target point to also be on the curve,
producing oscillation. After this result, lookahead adaptation beyond speed was ruled out."

### Why It Was Selected

The curvature-adaptive experiment (kCurv=2.0, shorter lookahead on curves) produced the
largest single-experiment regression in the project (-141 pts). This ruled out any further
curvature-based lookahead reduction. The physically correct direction (longer lookahead on curves)
was not tested — but the speed-linear baseline already achieved 98.1% without it.

### What This Reveals About Engineering Judgment

When theory and experiment contradict, trust the experiment — then revisit the theory. The
counter-intuitive result (shorter lookahead hurts on curves) follows from pure pursuit arc
geometry: the minimum stable lookahead on a curve of radius R is proportional to R. Understanding
the mechanism after the fact is valuable, but the experimental evidence was sufficient to rule
out the direction.

---

## Section A: Strongest Decisions

| Decision | Why it is strong | Evidence |
|----------|-----------------|---------|
| DEC-02 (per-track CFG) | Evidence-based: plateau at 6963 was confirmed before architecture change; +97 pts after | 6963→7060 trajectory |
| DEC-03 (EMA before limiter) | Confirmed by hard experiment — wrong order = Grand Prix collision | H17 collision |
| DEC-06 (bypass floors) | Floors were discovered empirically through collisions — they are physical constraints, not conservative choices | Overnight 2.0 collision experiments |

---

## Section B: Weakest Decisions

| Decision | Why it is weak | What I'd do differently | Honest recovery |
|----------|---------------|------------------------|----------------|
| Running 150 experiments without verifying the collision detector | The silent failure assumption was never tested before starting; should have deliberately triggered a collision on day 1 | Run a "collision smoke test" as the first experiment in any automated run | "The collision detector had a silent bug that I fixed partway through. All results from before the fix were re-validated in a second overnight run." |
| DEC-07 direction for curvature (shorter not longer) | Tested the wrong direction first (-141 pts); the correct direction (longer on curves) follows from theory but was never tested | Derive the pure pursuit stability condition before choosing the test direction | "I tested curvature-adaptive lookahead in the wrong direction. After the result, I understood why — pure pursuit needs longer lookahead on curves. I did not test the correct direction due to time constraints." |

---

## Section C: Decisions Driven by Constraints

| Decision | Constraint | Unconstrained choice |
|----------|-----------|---------------------|
| Single JavaScript file | Submission format requires one file; no imports | Separate modules: controller, reference generator, obstacle FSM, track classifier |
| Hill-climbing search | Safety floors make global optimizers unsafe; each collision corrupts the signal | Bayesian optimization with a safe exploration wrapper and collision constraint |
| Pure pursuit (not MPC) | No dynamics model accessible from simulator API | MPC with full vehicle model if dynamics were observable |

---

## Section D: Decisions Made Without Enough Evidence

| Decision | Missing evidence | Risk accepted | Did it work out? |
|----------|----------------|--------------|-----------------|
| kLookSpeed locked at 0.20 after exhaustive testing | Only tested all directions on all tracks — no theoretical justification for optimality | May not be globally optimal | Yes — 165 experiments confirmed no direction improved it |
| isLoop8 threshold of 2.5 m | Empirically set for the 3 known tracks; not derived from path geometry theory | Wrong threshold could misclassify a future track | Works for all 3 known tracks; unknown tracks fall back to universal |

---

## Section E: Decisions I Must Be Able to Defend

| Decision | Why it will be challenged | One-sentence defense | Full defense |
|----------|--------------------------|---------------------|-------------|
| DEC-01 (pure pursuit not MPC) | MPC is the "right" choice for robotics path tracking | "MPC requires a dynamics model that was not accessible from the simulator API; pure pursuit reached 98.1% without one." | Pure pursuit is geometrically correct for this problem, fast, interpretable, and tunable with few parameters. MPC was prototyped but not submitted because it requires a vehicle dynamics model (unavailable), is harder to debug with noisy inputs, and the practical gap to the theoretical MPC ceiling was small given the 7060/7200 result. |
| DEC-04 (hill-climbing) | Global search would be more efficient | "Safety floors make global search unsafe; -600 collision penalties corrupt the optimization signal; hill-climbing found 98.1% safely." | When the objective function has hard discontinuities (collision = -600), global optimizers propose unsafe parameter values and corrupt their own model. Conservative local search from a safe baseline reaches the same optimum safely. 369 experiments confirmed we were at the CFG ceiling — not a local minimum artifact. |
| DEC-06 (frozen bypass params) | "You could have tightened them more and gotten more accuracy" | "Every tightening attempt caused a collision. The floors are physical constraints, not conservative choices." | bypassMinScale=0.50 confirmed COLLISION in Overnight 2.0. maxLateralFromPath=1.5 m = COLLISION. safetyMargin=0.35 m = -59 acc. These are not conservative defaults — they are the physical minimum clearance required by the obstacle geometry. There is no tuning that changes the obstacle radius. |

---

## Decision Quality Assessment

| Decision | Reasoning quality | Outcome quality | Verdict |
|----------|-----------------|----------------|---------|
| DEC-01 (pure pursuit) | 🟢 Strong — alternatives considered, constraints identified | 🟢 Good — 98.1% achieved | Good decision |
| DEC-02 (per-track CFG) | 🟢 Strong — plateau confirmed first, then architecture change | �� Good — +97 pts | Good decision |
| DEC-03 (EMA ordering) | 🟢 Strong — confirmed by experiment | 🟢 Good — collision ruled out | Good decision |
| DEC-04 (hill-climbing) | 🟢 Strong — safety constraint clearly argued | 🟢 Good — reached CFG ceiling | Good decision |
| DEC-07 (curvature direction) | 🔴 Weak — tested wrong direction first | 🔴 Bad — -141 pts | Bad decision (learned from) |
| Collision detector assumption | 🔴 Weak — never tested against a real collision | 🔴 Bad — 7 false KEEPs, 150-exp re-run | Bad decision (fixed in Overnight 2.0) |

---

## Interview Summary Table

| Decision | Problem | Chosen | Best alternative | Why chosen wins | Biggest risk |
|----------|---------|--------|-----------------|----------------|-------------|
| DEC-01 | Need control law without dynamics model | Pure pursuit + PD | MPC | No model needed; interpretable; 98.1% achieved | MPC theoretical ceiling unknown |
| DEC-02 | Conflicting per-track optima | Per-track CFG | Universal config | +97 pts; universal plateaued at 6963 | Classifier must be correct |
| DEC-03 | EMA + rate limiter ordering | EMA first | Rate limiter first | Wrong order = Grand Prix collision (H17) | Code change could reintroduce wrong order |
| DEC-04 | Search under collision floors | Hill-climbing | Bayesian optimization | Safe; interpretable; 369 exps reached CFG ceiling | May miss multi-parameter interactions |
| DEC-05 | Identify track from geometry | pathIsLoop + isLoop8 | Closure distance alone | Can't distinguish F-ish from GP with closure alone | Fails on unknown 4th track |
| DEC-06 | Obstacle bypass parameters | Freeze all floors | Tighten incrementally | Every tightening = collision; floors are physical | None if floors respected |
| DEC-07 | Curvature-adaptive lookahead | Speed-linear only | Shorter lookahead on curves | Curvature-shorter → -141 pts (confirmed) | Longer-on-curves direction not tested |
