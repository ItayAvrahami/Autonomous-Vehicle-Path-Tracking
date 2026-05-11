# 02 — Deep Understanding

> **Purpose:** Explain the system deeply and clearly — not as a Q&A list, but as a coherent
> technical narrative. After reading this document, you should be able to explain the project
> to a senior engineer, defend every design choice, and reason about failure modes.
>
> Fill each section by forcing yourself to write in complete sentences. Bullet points are allowed
> only inside tables or short enumerations. Everything else should read as explanation.

---

## 1. Project in One Paragraph

> Write exactly one paragraph. It must answer: what is the system, what does it do, what is the
> input, what is the output, and why does it exist. No bullet points. No jargon without definition.
> If you cannot write this in one paragraph, you do not yet understand the project.

<!-- FILL: One dense, precise paragraph. Aim for 80-120 words. -->

---

## 2. End-to-End Pipeline

> Describe the full flow from raw input to final output. Start from the moment the system receives
> data, trace every transformation, and end at the command output. Be specific about what changes
> at each step and why.

### 2.1 Inputs

> What does the system receive? Where does each input come from? What are its units, range, and
> known noise characteristics?

| Input | Type | Units / Range | Source | Noise / caveats |
|-------|------|--------------|--------|-----------------|
| path | Array of {x,y} | meters | Simulator | No noise — ground truth waypoints |
| pose | {x, y, heading, speed} | meters, radians, m/s | Simulator | NOISY — true state not directly observable |
| lookaheadDist | number | meters | Simulator params | Fixed per call |
| params | {lookaheadDist, vMax, kSteering, alpha} | mixed | Simulator | API-provided, mostly overridden by internal CFG |
| obstacles | Array of {x, y, r} | meters | Simulator | Ground truth positions |

### 2.2 Processing Steps (in order)

> For each step: what comes in, what transformation happens, what comes out, and why this step
> exists. If a step could be skipped, explain what would break.

**Step 1 — Track Detection:**
<!-- What geometry heuristics classify the track? What state does this set? What breaks if wrong? -->

**Step 2 — CFG Override Merge:**
<!-- How does per-track config get applied? What is the merge order? What is the fallback? -->

**Step 3 — Pose Filtering (EMA):**
<!-- Which pose components are filtered? What are the beta values? Why filter before using pose? -->

**Step 4 — Nearest Index Search:**
<!-- How is the closest path point found? What window size is used and why? What breaks if window is too small? -->

**Step 5 — Lookahead Point Computation:**
<!-- How is the target point found ahead? How does speed affect it? What happens at path end? -->

**Step 6 — Obstacle Detection and State Machine:**
<!-- When does the state switch from path to detour? How is the detour target computed? When does rejoin trigger? -->

**Step 7 — Steering Computation:**
<!-- What is the full steering formula? What is the order of EMA and rate limiter? Why does order matter? -->

**Step 8 — Throttle Computation:**
<!-- How is speed commanded? What triggers slowdown? What caps maximum speed? -->

### 2.3 Outputs

| Output | Type | Range / Constraints | Consumed by |
|--------|------|---------------------|-------------|
| steering | number | [-1, 1] clamped | Simulator actuator |
| throttle | number | [-1, 1] clamped | Simulator actuator |

---

## 3. Main Components

> For each component: what is its single responsibility, what does it depend on, and what would
> break if it were removed or replaced?

### Component 1: Reference Generator (computeLookaheadPoint)

**Responsibility:**
<!-- One sentence: what does this component and only this component produce? -->

**Inputs it consumes:**
<!-- List only what it directly reads -->

**Outputs it produces:**
<!-- The {x,y} lookahead target point -->

**What breaks without it:**
<!-- Controller has no target to steer toward -->

**Key logic:**
```
nearestIdx = argmin distance(path[window], pose) over local window
lookaheadDist = lookaheadMin + kLookSpeed * pose.speed
lookaheadPoint = path point at cumulative distance = lookaheadDist ahead of nearestIdx
```

---

### Component 2: Steering Law (in computeControl)

**Responsibility:**
<!-- Convert heading error and cross-track error into a steering command -->

**Key formula:**
```
headingError = atan2(target.y - pose.y, target.x - pose.x) - pose.heading_filtered
steer_cmd = kH * headingError + kPH * d(headingError)/dt + kCT * crossTrackError
```

**What breaks without it:**
<!-- Raw error → steering with no damping or cross-track correction -->

---

### Component 3: Signal Smoother (EMA + Rate Limiter)

**Responsibility:**
<!-- Smooth and bound the steering command before it reaches the actuator -->

**Key ordering rule:**
```
steerSmooth = (1 - alphaEff) * prev + alphaEff * steer_cmd    // EMA FIRST
delta       = clamp(steerSmooth - prev, -maxSteerStep, +maxSteerStep)  // LIMITER SECOND
finalSteer  = prev + delta
```

**What breaks if order is reversed:**
<!-- Too much lag on fast maneuvers -> collision. Confirmed by experiment H17. -->

---

### Component 4: Obstacle FSM (Detour State Machine)

**Responsibility:**
<!-- Detect obstacle in corridor, switch to detour mode, compute bypass target, rejoin path -->

**States:**
```
path -> detour -> rejoin -> path
```

**What breaks without it:**
<!-- Robot drives through obstacle -> -600 per hit -->

---

### Component 5: Track Classifier

**Responsibility:**
<!-- Identify track ID from path geometry so correct CFG override is applied -->

**Algorithm:**
```
pathIsLoop = closureDist(path[0], path[-1]) < threshold
isLoop8    = any non-terminal segment within 2.5m of path[0]
trackId:   0=S-Curve (!loop), 1=Figure-ish (loop+8), 2=GP (loop, not-8)
```

**What breaks without it:**
<!-- Wrong CFG applied -> wrong kH/kPH/kTurnSlow for the track -> score regression -->

---

## 4. Data / Signal / Control Flow

### 4.1 Flow Diagram

```
pose (noisy) ──→ [EMA filter] ──→ pose_filtered
path         ──→ [Track Classifier] ──→ trackId ──→ [CFG Merge] ──→ active CFG
                                                          │
pose_filtered + path + active CFG ──→ [Nearest Index Search] ──→ nearestIdx
nearestIdx + pose_filtered + active CFG ──→ [Lookahead Compute] ──→ targetPoint
                                                          │
                                               [Obstacle FSM] ──→ override targetPoint?
                                                          │
pose_filtered + targetPoint + active CFG ──→ [Steering Law] ──→ steer_cmd
                                         ──→ [Throttle Law] ──→ throttle_cmd
                                                          │
                                          [EMA + Rate Limiter] ──→ finalSteer
                                                          │
                                                    [Output: {throttle, steering}]
```

### 4.2 Where State Lives

| State variable | Meaning | Resets when | Risk if stale |
|---------------|---------|-------------|---------------|
| prevSteering | Last steering output (for EMA and rate limiter) | Track change / reset | Wrong EMA baseline -> steering jump |
| nearestIdx | Current position along path | Each tick (updated) | Window search fails if too stale |
| detourState | Current FSM state (path/detour/rejoin) | Obstacle cleared + rejoin complete | Stuck in detour mode after obstacle passed |
| sidelock | Which side of obstacle to bypass | New obstacle encounter | Wrong side selection -> collision |
| finalHold | Terminal stop state for Figure-ish | Lap completion + endpoint reached | Never arms -> robot overshoots endpoint |
| trackId | Detected track classification | Path change | Wrong CFG applied to wrong track |

### 4.3 Most Sensitive Points

<!-- FILL: Describe 2-3 points in the pipeline where a bug caused the largest regression.
     Example: collision detection silent failure, EMA ordering, betaHeading=0.22 crash -->

---

## 5. Core Mechanisms

### 5.1 Speed-Adaptive Lookahead

**Formula:**
```
lookaheadEff = lookaheadMin + kLookSpeed * speed
             = 1.2 + 0.20 * speed

At speed=6.0 m/s: lookaheadEff = 2.7 m   (lookaheadMax=4.5 is never reached)
```

**Intuition:**
<!-- At higher speeds the robot needs to "look further ahead" to have time to react.
     At low speeds, shorter lookahead gives tighter tracking. -->

**Key parameters:**

| Parameter | Role | Tuned value | Sensitivity |
|-----------|------|-------------|-------------|
| lookaheadMin | Minimum lookahead at zero speed | 1.2 m | Low — tested 1.5->1.2, no difference |
| kLookSpeed | How much lookahead grows with speed | 0.20 | LOCKED — all directions rejected |
| lookaheadScale | Per-track multiplier on lookaheadDist | 0.95 on GP, 1.0 elsewhere | CRITICAL on Figure-ish: any change +-0.05 = -55 to -85 acc |

---

### 5.2 Steering EMA + Rate Limiter

**Formula:**
```
alphaEff    = clamp(0.35 + alphaOffset, 0, 1) = clamp(0.35 - 0.10, 0, 1) = 0.25
steerSmooth = (1 - 0.25) * prevSteering + 0.25 * steer_cmd
delta       = clamp(steerSmooth - prevSteering, -maxSteerStep, +maxSteerStep)
finalSteer  = prevSteering + delta
```

**Key parameters:**

| Parameter | Role | Tuned value | Sensitivity |
|-----------|------|-------------|-------------|
| alphaOffset | Shifts alphaUI to lower effective alpha | -0.10 (alphaEff=0.25) | +40 pts when changed from 0.085 -> -0.10 (Session 1) |
| maxSteerStep | Rate limiter cap per tick | 0.06 S-Curve, 0.07 others | CRITICAL: 0.05 global = -162 pts |
| throttleAlpha | EMA factor for throttle | 0.60 global, 0.75 S-Curve | +19 pts in Session 1 |

---

### 5.3 Per-Track CFG Override Architecture

**Formula:**
```javascript
// On every call:
applyTrackCFG()
// Merges CFG_TRACK_OVERRIDES[trackId] on top of CFG_UNIVERSAL_BEST
// fixedInputCalib nested object is deep-merged separately
// Unknown track (-1) falls back to CFG_UNIVERSAL_BEST (6963 baseline)
```

**Final per-track values (score 7060):**

| Param | S-Curve (0) | Figure-ish (1) | Grand Prix (2) |
|-------|------------|---------------|---------------|
| kH | 1.60 | 1.30 | 1.45 |
| kPH | 0.15 | 0.03 | 0.05 |
| kTurnSlow | 0.55 | 0.60 | default |
| alphaOffset | -0.10 | default | -0.10 |
| vMaxCap | 5.0 | 6.0 | 5.5 |
| steeringScale | default | 0.57 | 0.50 |

---

## 6. Important Assumptions

| Assumption | Where it is made | What breaks if violated | Evidence it holds |
|-----------|-----------------|------------------------|-------------------|
| Pose is noisy but bounded (not teleporting) | EMA filter design | EMA produces wildly wrong filtered value | Problem statement says "sensor noise" |
| Path waypoints are in order along the track | Nearest-index forward window search | Window misses actual nearest point | All 3 tracks confirmed ordered |
| Obstacles are static (do not move) | Side-lock in FSM | Lock becomes wrong mid-detour | Simulator confirmed static obstacles |
| Track geometry repeats every loop | Cyclic lookahead and progress detection | Robot loses track position on lap 2 | Confirmed on Figure-ish and GP |
| The 3 known tracks are the only ones tested | Track classifier has 3 branches only | Unknown track gets 6963 fallback, not optimal | Challenge spec implies fixed track set |
| Completion bonus (400) requires reaching path end | Terminal stop logic | Early stop loses 400 pts per track | Confirmed by early-stop experiment failure |

---

## 7. Failure Modes and Edge Cases

### 7.1 Graceful Degradation

<!-- When does the system continue working but with reduced performance? -->
<!-- Example: unknown track falls back to CFG_UNIVERSAL_BEST (6963 vs 7060) -->

### 7.2 Hard Failures

| Failure | Trigger | Effect | Fixed? |
|---------|---------|--------|--------|
| Robot drives through obstacle | bypassMinScale too low or detourPathBlend too high | -600 per hit | Yes — safety floors confirmed in Overnight 2.0 |
| Robot never stops on Figure-ish | pathIsLoop false positive -> terminalMode disabled | Loses 400 completion bonus | Yes — isLoop8 classifier added |
| Controller too laggy to avoid obstacle | 2nd EMA placed after rate limiter | Collision on Grand Prix | Yes — EMA moved before limiter |
| Wrong CFG applied | Track misclassified | Score regression (wrong kH, kPH, etc.) | Yes — isLoop8 classifier prevents this |

### 7.3 Silent Failures

> The most dangerous class — the system produces output and appears to work, but something is wrong.

<!-- FILL: The collision detection DOM bug is the primary example.
     The script checked .result-summary text for "collision" — this text NEVER contained "collision".
     The real penalty appeared as a 5th .rr-val DOM element which was never read.
     Python recomputed total = acc+prog+smooth+bonus, silently ignoring the -600.
     Seven false KEEPs were accepted before the bug was found.
     Detection: only noticed when Overnight 2.0 could not reproduce those KEEPs. -->

### 7.4 Edge Cases

| Edge case | Why it is hard | How the system handles it |
|-----------|---------------|--------------------------|
| Figure-ish start ≈ end (closure false positive) | Closure distance alone misclassifies as loop | isLoop8 heuristic checks for bowtie segment crossing |
| Path end on loop track | Robot should keep circulating, not stop | terminalMode disabled for loop tracks (unless isLoop8) |
| Obstacle on tight S-Curve | Lateral clearance geometrically constrained | All bypass params frozen — any reduction causes collision |
| Center crossing of Figure-ish (index ~5) | Looks like path end by index fraction | Guard changed to nearestIndex >= len-3, not > len*0.5 |
| Two Python runners sharing Chromium port | All scores return 0 | Kill stale PIDs before launching |

---

## 8. Design Logic

### 8.1 Why per-track overrides instead of a single adaptive controller?

<!-- The 3 tracks have conflicting optima. kH=1.30 is optimal for Figure-ish but
     causes loss on S-Curve (kH=1.60 needed). No single value satisfies both.
     Per-track overrides are the minimum-complexity solution to this conflict.
     A fully adaptive controller would require either a learned model or more
     measured signals (curvature, track width) not available in the API. -->

### 8.2 Why pure pursuit + PD, not MPC?

<!-- MPC was considered (agent_controller_mpc.js exists). It was not tuned or submitted.
     Pure pursuit + PD is deterministic, fast, and interpretable. Every parameter has a
     known effect. MPC requires a dynamics model and an optimizer running each tick --
     both are harder to tune and debug in a browser simulation environment with
     noisy pose inputs and no explicit dynamics model. -->

### 8.3 Why hill-climbing (one-at-a-time parameter search)?

<!-- 300+ experiments across all sessions. One-at-a-time was chosen because:
     1. The search space has many locked parameters (any move causes collision)
     2. Interactions between parameters are weak except for a few known combos
     3. Automated runner makes it cheap to try one param per experiment
     4. The scoring function is noisy (+/-5-10 pts) -- multi-param combos
        are harder to evaluate because it is unclear which param caused the gain -->

### 8.4 What would change if the constraints changed?

<!-- If the scoring formula changed: the smoothness metric definition would need
     re-examination -- all smoothing decisions were made to optimize the current formula.
     If the API added curvature information: curvature-adaptive lookahead would be
     immediately viable (manual attempt with proxy curvature caused -141 pts).
     If there were 10+ tracks: manual per-track tuning would not scale --
     automated per-track optimization or a meta-learning approach would be needed. -->

---

## 9. Alternatives and Why They Were Not Chosen

### Alternative 1: Curvature-Adaptive Lookahead

**What it is:** Dynamically reduce lookahead distance on tight curves, increase it on straights.

**Why it was considered:** Standard guidance for pure pursuit controllers. Short lookahead on
curves should give tighter arc tracking.

**Why it was rejected:** Manual experiment with kCurv=2.0 caused -141 pts. Root cause:
pure pursuit geometry requires LONGER lookahead on tight curves to maintain smooth arcs.
Shorter lookahead causes the target point to also be on the curve, creating oscillation.
The formal dynamic version from future_upgrades.md was not implemented.

---

### Alternative 2: MPC (Model Predictive Control)

**What it is:** An optimizer that solves a finite-horizon control problem each tick, predicting
future states and minimizing a cost function over a time window.

**Why it was considered:** Higher theoretical ceiling for accuracy -- can anticipate curves
and optimize multi-step trajectories. `agent_controller_mpc.js` was built.

**Why it was rejected:** Requires an explicit dynamics model (unavailable), is computationally
heavier (risk in browser simulation), and is much harder to debug with noisy inputs. Pure pursuit
+ PD reached 7060/7200 (98.1%) -- the practical gap was small enough that complexity was not justified.

---

### Alternative 3: Reducing Obstacle Bypass Width

**What it is:** Tighter detour arc by reducing bypassMinScale, safetyMargin, or maxLateralFromPath.

**Why it was considered:** Tighter bypass = smaller detour = less deviation from path = better accuracy.

**Why it was rejected:** Every attempt to tighten any bypass parameter caused a collision.
The obstacle geometry in the simulator defines a physical minimum clearance radius. This is
a geometric constraint, not a tuning preference.

---

## 10. What Is Easy to Misunderstand

| Wrong belief | Correct understanding | Evidence |
|-------------|----------------------|---------|
| ❌ Shorter lookahead on curves improves accuracy | ✅ Pure pursuit needs LONGER lookahead on curves for smooth arcs | kCurv=2.0 experiment: -141 pts |
| ❌ More smoothing (lower alpha) is always safer | ✅ Too much lag (betaHeading=0.22) causes accuracy crash (-136 pts) | Session 2 experiment |
| ❌ The rate limiter should come before EMA | ✅ EMA must come FIRST. Rate limiter after EMA caps a pre-smoothed signal | H17: 2nd EMA post-limiter -> COLLISION |
| ❌ .result-summary text detects collisions | ✅ Collision = 5th .rr-val DOM element. result-summary never contains "collision" | Bug 1, context.md |
| ❌ lookaheadMax is the binding lookahead constraint | ✅ At max speed 6.0, effective lookahead = 2.7m. lookaheadMax=4.5 is never reached | kLookSpeed analysis in lessons.md |
| ❌ Progress and completion bonus can be improved by tuning | ✅ Both are MAXED at 700+400 on all tracks. Only accuracy and smoothness have room | Score analysis -- 7200 theoretical max |
| ❌ bypassMinScale is a conservative default worth reducing | ✅ It is a HARD FLOOR. 0.50 confirmed collision in Overnight 2.0 | FU-P2 experiment |
| ❌ betaSpeed on S-Curve is a safe tuning direction | ✅ 0.08 caused -83 acc, 0.15 caused -83 acc. Never set betaSpeed on S-Curve | Bug 4, context.md |

---

## 11. Intuitive Mental Model

### The core analogy

<!-- The controller is like a driver who:
     - Looks a fixed distance ahead on the road (pure pursuit lookahead)
     - Turns the wheel proportionally to how far off that point is from straight ahead (kH)
     - Eases off the correction if already turning the right way (kPH, D term)
     - Adjusts how tightly they hold the wheel depending on the road (per-track CFG)
     - Has a minimum reaction time that cannot be shortened without losing control (rate limiter)
     - Sees the road slightly blurry (EMA filter on noisy pose) -->

### What the system is optimizing for

<!-- Every tick, the controller wants: be as close to the path centerline as possible (accuracy),
     change steering commands as little as possible (smoothness), and move forward as fast as
     possible without hitting anything (progress + zero collisions).
     These goals conflict: fast correction = high steering jerk. The tuning process found the
     Pareto-optimal parameter values that balance these three objectives. -->

### The key tension

<!-- Accuracy vs. Smoothness: tighter path tracking requires faster steering corrections,
     which increases jerk and hurts the smoothness score. The key insight from Session 1
     was that reducing alpha (more steering smoothing) improved BOTH simultaneously --
     because the accuracy was being hurt by noisy corrections, not by insufficient gain.
     The real tradeoff is: noise-driven error vs. geometry-driven error. -->

---

## 12. What I Should Be Able to Explain Verbally

> Practice each item until you can explain it in 30-90 seconds without notes.

- [ ] What the controller does and what the scoring model rewards (30 sec)
- [ ] The end-to-end pipeline from noisy pose to final steering+throttle output (90 sec)
- [ ] How pure pursuit lookahead works and why short lookahead on curves is wrong (60 sec)
- [ ] What EMA filtering does, why alpha matters, and the sweet spot (45 sec)
- [ ] The full steering formula: P + D + CT terms and what each contributes (60 sec)
- [ ] Why EMA must come before the rate limiter and what happens if reversed (45 sec)
- [ ] How the per-track CFG works: track detection, override merge, fallback (60 sec)
- [ ] The collision detection bug: what was checked, why it was wrong, what the fix is (60 sec)
- [ ] The Figure-ish false loop detection bug and the isLoop8 fix (45 sec)
- [ ] The biggest single gain in the project and what caused it (Session 1: alpha + throttle, +59 pts)
- [ ] Why 7060 instead of 7200: what the remaining 140 pts are and why they were not recovered (45 sec)
- [ ] What you would implement next with more time (PID-FF: I term + curvature feed-forward)

> **Self-test:** Cover this document and explain each item above without notes.
> If you hesitate, return to the relevant section and revise until fluent.
