# 07 — Interview Traps and Weak Points

> **Purpose:** This document maps every area where your project defense is vulnerable.
> It is intentionally adversarial. Read it before any technical interview.
> Its goal is to help you either fix the weakness or prepare an honest, credible recovery.
>
> **How to use:**
> 1. Read each trap. Ask yourself: "If asked this, what would I say right now?"
> 2. If the answer is vague, defensive, or uncertain → write the honest recovery in the recovery field.
> 3. Do not memorize scripts. Know the facts. The recovery phrases are starting points, not verbatim answers.
> 4. The most dangerous traps are the ones that feel safe — where you think you know the answer but the follow-up exposes you.

---

## Section 1: Unsupported Claims

> Claims that sound confident but rest on thin evidence. Interviewers target these first.
> Each one below is a claim template — fill it with your actual claim and assess it.

---

### Trap 1.1 — "My controller is optimized"

**The claim:** You call your controller "optimized" or "tuned."

**What the interviewer hears:** A candidate who ran experiments but cannot define what optimal means.

**The attack:**
> "Optimized in what sense? Locally optimal? Globally optimal? Over which parameter space? With what guarantee?"

**Why this is weak:**
<!-- Hill-climbing finds a local optimum. The search space was not fully explored.
     "Optimized" is technically wrong — "best found under the given search strategy" is correct. -->

**Honest recovery:**
> "I found the best-performing configuration within the parameters I explored using
> a one-at-a-time hill-climbing strategy. I cannot claim it is globally optimal —
> there may be better configurations I did not explore."

---

### Trap 1.2 — Claiming a score without being able to decompose it

**The claim:** "We scored [X]/[Y]."

**The attack:**
> "Break that down. Where did each point come from? Which track contributed the most?
> Which metric was weakest? Why?"

**Why this is weak:**
<!-- Candidates often cite the total score without having internalized the track-by-track,
     metric-by-metric breakdown. The score is only meaningful if you can explain it. -->

**Honest recovery:**
<!-- FILL: Insert your track-by-track score breakdown here.
     Format: "S-Curve: acc=X, sm=Y, prog=Z, bonus=W | Figure-ish: ... | Grand Prix: ..."
     Know this cold. Do not look it up in the interview. -->
> "The total is [X]. It breaks down as: [specific breakdown by track and metric].
> The gap to max is [N] points, primarily due to [specific constraint or metric]."

---

### Trap 1.3 — "The system handles obstacles well"

**The claim:** "Our obstacle avoidance is robust."

**The attack:**
> "How do you know? How many obstacle scenarios did you test? What is the minimum
> clearance at which it fails? What is the failure mode?"

**Why this is weak:**
<!-- If safety floors were discovered by accident (collision during experiment), the system
     was NOT robust — it was fragile, and the floors were discovered reactively. -->

**Honest recovery:**
> "The obstacle avoidance was functional and safe within the tested parameter ranges.
> I know the hard floors below which collisions occur — [state values]. I discovered
> those floors experimentally, not by design. The approach is conservative by necessity,
> not by optimality."

---

### Trap 1.4 — Claiming improvements are additive

**The claim:** "Each improvement added [X] points."

**The attack:**
> "Were the improvements truly independent? Could two changes interact negatively?
> Did you ever verify that stacking all your changes together was monotonically better?"

**Why this is weak:**
<!-- Parameter interactions are real. An improvement at one value may be cancelled by
     a later change to another parameter. The total score is a joint function of all params,
     not a sum of individual contributions. -->

**Honest recovery:**
> "I verified the final configuration as a whole. Individual gains were estimated
> by single-parameter comparison, which assumes weak interactions. The final combined
> score [X] is what I can actually claim with confidence."

---

## Section 2: Hidden Assumptions

> Assumptions embedded in your design that you may not have consciously articulated.
> When the interviewer surfaces them, you need to agree, explain why, and defend or concede.

---

### Trap 2.1 — The path is ground truth

**Hidden assumption:** Path waypoints are exactly correct (no noise, no latency, no discretization error).

**The attack:**
> "How sensitive is your controller to path quality? What if waypoints were sparse or noisy?"

**Why it matters:**
<!-- Pure pursuit with sparse waypoints → lookahead point jumps → oscillation.
     EMA filtering on pose does NOT help if the path itself is wrong. -->

**Recovery:**
> "The path is treated as ground truth because the problem statement specifies it as such.
> If waypoints were sparse or noisy, I would need to add path smoothing upstream of the
> controller. That was not required here."

---

### Trap 2.2 — The simulator is a faithful model of the real world

**Hidden assumption:** What works in the simulator will work on a physical robot.

**The attack:**
> "Your tuned parameters are specific to this simulator. How would you transfer this to hardware?"

**Why it matters:**
<!-- Simulator-tuned parameters rarely transfer directly. Real actuators have delays, nonlinearities,
     and dynamics that the simulator abstracts away. kH=1.60 in simulation ≠ kH=1.60 on hardware. -->

**Recovery:**
> "This was a simulation-only challenge. For hardware transfer, I would expect to retune
> the gains — particularly kH, kPH, and the EMA alphas — against the real actuator response.
> The architecture (pure pursuit + PD + per-track CFG) would likely transfer, but the
> specific values would not."

---

### Trap 2.3 — 3 tracks are all that exist

**Hidden assumption:** The classifier handles all cases because you know there are exactly 3 tracks.

**The attack:**
> "What if a 4th track were added? What would your system do?"

**Why it matters:**
<!-- The classifier falls back to CFG_UNIVERSAL_BEST for unknown tracks. This may be
     suboptimal but not catastrophic — unless the new track has obstacle geometry that
     requires different bypass parameters. -->

**Recovery:**
> "The system degrades gracefully to a universal best-effort config for unknown tracks.
> The gain from per-track tuning is ~100 pts per track. For a new track, I would need
> to run a new sweep. The architecture supports this — it is a data entry problem, not
> a redesign problem."

---

### Trap 2.4 — Score noise is negligible

**Hidden assumption:** Each experiment result is a reliable signal.

**The attack:**
> "You claimed a +5 pt gain from a single parameter change. How do you know that's real
> and not noise?"

**Why it matters:**
<!-- If score noise is ±5-10 pts, a +5 pt gain may not be reproducible.
     Only gains of >10-15 pts are clearly above noise. Smaller gains require multiple runs. -->

**Recovery:**
> "Gains below ~10 pts are ambiguous given the observed score variation.
> I only promoted changes with gains clearly above that threshold, or verified
> borderline cases with a second run. The final score was verified [N] times."

---

## Section 3: Theory Gaps

> Areas where your implementation is correct but your theoretical explanation may be shaky.
> These are the questions where candidates say the right thing but for the wrong reason.

---

### Trap 3.1 — Pure Pursuit Geometry

**The gap:** Most candidates know "pure pursuit computes a steering angle toward a lookahead point."
They do not know the full geometric derivation.

**The attack:**
> "Derive the pure pursuit steering formula from first principles. What is the relationship
> between the lookahead distance, the lateral error, and the commanded curvature?"

**What you need to know:**
<!-- The pure pursuit law computes the curvature κ of the arc from the robot to the lookahead
     point: κ = 2L / d² where L is the lateral offset to the lookahead point and d is the
     lookahead distance. Steering angle = arctan(κ * wheelbase). In software form this is
     approximated as a heading error + cross-track error proportional term. -->

**Recovery if you don't know the derivation:**
> "I used pure pursuit at the algorithmic level — computing heading error to the lookahead
> point rather than deriving the arc curvature from first principles. The full geometric
> derivation (κ = 2L/d²) maps back to the same proportional form I implemented."

---

### Trap 3.2 — EMA vs. Kalman Filter

**The gap:** You used EMA. A theoretically sophisticated interviewer will ask why not Kalman.

**The attack:**
> "EMA is a first-order IIR filter. For noisy sensor fusion, shouldn't you use a Kalman filter?
> What does EMA miss that Kalman provides?"

**What you need to know:**
<!-- Kalman optimally weights predictions and measurements based on known noise covariances.
     EMA is a fixed-weight IIR filter — equivalent to Kalman only when process noise and
     measurement noise are stationary and known.
     The practical reasons to use EMA: (1) only one signal (no fusion needed), (2) no
     dynamics model available for Kalman prediction step, (3) EMA is tunable with one
     parameter, (4) the alpha value can be treated as the implicit noise/dynamics tradeoff. -->

**Recovery:**
> "EMA is appropriate here because there is only one signal per state variable (no sensor
> fusion), and no dynamics model is available for a Kalman prediction step. EMA's alpha
> implicitly encodes the noise/dynamics tradeoff. For a hardware system with multiple
> sensors and known dynamics, Kalman would be the right choice."

---

### Trap 3.3 — Control Stability Analysis

**The gap:** You have a working controller, but you have not formally analyzed its stability.

**The attack:**
> "Is your controller provably stable? What are the conditions under which it could oscillate
> or diverge?"

**What you need to know:**
<!-- Pure pursuit with a fixed lookahead is provably stable for straight paths under mild
     conditions. For curved paths with small lookahead, it can oscillate (limit cycle behavior).
     The rate limiter prevents oscillation but may cause lag-induced instability on fast curves.
     You have no formal stability proof — only empirical stability over 300+ experiments. -->

**Recovery:**
> "I verified stability empirically across all 3 tracks and hundreds of parameter combinations.
> I did not perform a formal stability analysis (Lyapunov, root locus, etc.). The rate limiter
> and EMA bound the steering magnitude and rate of change, which in practice prevents
> oscillation, but this is a heuristic guarantee, not a formal one."

---

### Trap 3.4 — Why is the D term in steering, not throttle?

**The gap:** Your PD controller applies only to steering. Why not to throttle too?

**The attack:**
> "You have a P and D term for steering. Why only P for throttle? What would a throttle D
> term do?"

**What you need to know:**
<!-- Throttle D would damp speed oscillation (prevent hunting around the target speed).
     In practice, the throttle EMA already provides damping. A D term on throttle is
     more useful when there is significant speed overshoot. If speed control is stable
     with just EMA, the D term adds complexity for minimal gain. -->

**Recovery:**
<!-- FILL: Did you experiment with throttle D? What happened? If not, explain the reasoning above. -->

---

## Section 4: Implementation Gaps

> Places where your code does something non-obvious, potentially wrong, or fragile.
> These are questions that require you to know your own code well.

---

### Trap 4.1 — How robust is your nearest-index search?

**The attack:**
> "You search for the nearest point in the path. What happens if the robot is significantly
> off the path? Can the search fail?"

**What you need to know:**
<!-- The search uses a forward window from the last known nearest index.
     If the robot deviates far from the path (e.g., after a bad obstacle bypass),
     the window may not include the true nearest point → nearestIdx stalls or jumps.
     The window size is a critical parameter. Too small → misses the true nearest on
     fast recovery. Too large → can lock onto a wrong segment ahead on loop tracks. -->

**Recovery:**
<!-- FILL: What is your window size? What is the failure behavior if it misses? -->

---

### Trap 4.2 — How do you prevent the obstacle FSM from getting stuck?

**The attack:**
> "What if the robot is in detour mode and never satisfies the rejoin condition?
> Does it loop forever? What is the timeout?"

**What you need to know:**
<!-- FILL: What is the exact rejoin condition? Is there a timeout or distance guard?
     What happens if the detour target itself is inside the obstacle radius? -->

**Recovery:**
<!-- FILL: Describe the actual behavior and any guards you implemented. If there is no
     timeout, acknowledge it as a known fragility and explain why it did not manifest
     in the 3 tested tracks. -->

---

### Trap 4.3 — What happens on tick 1?

**The attack:**
> "On the very first control tick, your EMA has no previous value. What is the initial state?
> Could this cause a steering spike?"

**What you need to know:**
<!-- FILL: What is prevSteering initialized to? 0? The first computed steer_cmd?
     If 0, the first EMA output is: steerSmooth = (1-alpha)*0 + alpha*steer_cmd.
     If the first steer_cmd is large (sharp initial heading error), the output will be
     alpha * steer_cmd, which could be non-trivial. The rate limiter then caps the delta
     from 0 → steerSmooth, so the effective ramp-up rate is maxSteerStep/tick. -->

**Recovery:**
<!-- Describe the actual initialization and argue it is safe given your rate limiter. -->

---

### Trap 4.4 — How does the controller behave at the very end of the path?

**The attack:**
> "When nearestIdx approaches the last waypoint, what does your lookahead computation do?
> Does it clip? Wrap? Throw an error?"

**What you need to know:**
<!-- FILL: What is the actual behavior when cumulative lookahead arc length exceeds
     the remaining path length? Does it return the last waypoint? Does the loop-track
     path wrap around and pick up from waypoint 0?
     This is particularly relevant for Figure-ish (loop) where the robot is expected
     to keep circulating. -->

**Recovery:**
<!-- FILL: Describe the exact path-end behavior and confirm it was tested. -->

---

## Section 5: Bad Wording Risks

> Phrases that are technically vague, misleading, or that invite a sharper follow-up.
> Replace each with precise language.

| ❌ Avoid saying | ✅ Say instead | Why |
|----------------|---------------|-----|
| "I optimized the controller" | "I found the best configuration within a one-at-a-time hill-climbing search" | "Optimized" implies global optimality |
| "The system is robust" | "The system performed without failure across all 3 tested tracks and 300+ experiments" | "Robust" is undefined without a failure domain |
| "I tuned the PID" | "I have a P+D steering law and a separate EMA + rate limiter on the output" | This is not a PID. No integrator. |
| "We use machine learning" | Do not say this unless you actually do | Creates expectations you cannot defend |
| "The score is reproducible" | "The final score was verified N times. Score variation of ±5-10 pts was observed." | "Reproducible" is ambiguous without quantifying variance |
| "The controller converges" | "The controller was empirically stable in all tested conditions" | Convergence implies a formal proof |
| "I reduced oscillation" | "I reduced the amplitude of steering command variation, measured by the smoothness metric" | "Oscillation" is vague — specify what was measured |
| "The sensor noise is handled" | "The pose input is filtered with an EMA with effective alpha=X, chosen empirically" | "Handled" implies completeness |
| "The algorithm is O(n)" | State the exact complexity and what n refers to | Undefined complexity claims invite immediate attack |

---

## Section 6: Contradictions Between Claims and Reality

> Cases where what you might say in an interview contradicts what you actually did.
> Know these in advance and resolve the contradiction before the interview.

---

### Contradiction 6.1 — "I implemented X" vs. "X was never fully integrated"

**Pattern:** You mention a feature (MPC, curvature adaptation, feed-forward) that exists in the codebase but was never used in the final submission.

**Attack:**
> "You mentioned MPC. Did you submit that? What score did it achieve?"

**Resolution:**
> "MPC was prototyped but not submitted. The PIDFF controller was the final submission.
> I can describe what the MPC prototype did, but I cannot claim results from it."

---

### Contradiction 6.2 — "The bugs are fixed" vs. "7 results were based on a broken evaluation"

**Pattern:** You say the project is clean, but 7 historical KEEPs were accepted based on a broken collision detector.

**Attack:**
> "You had a collision detection bug. Were any of your kept results invalid? How do you know?"

**Resolution:**
> "Yes — [N] early KEEPs were accepted while the collision detector was broken. Those results
> were invalidated and not used in the final submission. The final score of [X] was verified
> with the corrected evaluator. I can state which specific experiments were affected."

---

### Contradiction 6.3 — "Per-track tuning improved results" vs. "the baseline was already good"

**Pattern:** You emphasize per-track tuning as a major contribution, but the baseline (single config) may have already been 95%+.

**Attack:**
> "How much did per-track tuning add vs. your baseline? Was it worth the complexity?"

**Resolution:**
> "The single-config baseline scored [X]. Per-track tuning added approximately [Y] points — 
> [Z]% of the total gain. Whether that tradeoff is worth the added complexity depends on 
> context. For this challenge, the marginal gain was [small/meaningful/large]."

---

### Contradiction 6.4 — "The architecture is modular" vs. "everything is in one file"

**Pattern:** You claim a modular design, but the controller is a single JavaScript file with no imports.

**Attack:**
> "You said the architecture is modular. Can you show me the module boundaries?
> What would it take to swap out the steering law?"

**Resolution:**
> "The implementation is in a single file due to the submission format constraint (one-file
> API). Internally, it is organized into clearly named functions with explicit input/output
> contracts. Modularity is functional, not file-based. To swap the steering law, you would
> replace the computeControl function — it has a defined interface."

---

## Section 7: Honest Recovery Answers

> When the interviewer finds a real weakness, these are credible, composed recoveries.
> The goal is not to hide the gap — it is to show intellectual honesty and good judgment.

---

### Recovery 7.1 — When you do not know the answer

**Template:**
> "I don't know the exact answer to that. Here is what I do know: [adjacent fact].
> Here is what I would investigate to find the answer: [concrete next step].
> Would that approach address what you're asking?"

**What this shows:** Intellectual honesty, ability to reason under uncertainty, structured thinking.

---

### Recovery 7.2 — When you did not try something that seems obvious

**Template:**
> "That approach occurred to me. I didn't pursue it because [honest reason: time, complexity,
> risk, or it was less promising than what I tried]. In retrospect, [I would/would not]
> have tried it if [condition]."

**What this shows:** Awareness of the alternative space, honest about scope decisions.

---

### Recovery 7.3 — When your result was worse than expected

**Template:**
> "The result was [X], which was [worse/less than] I expected. My hypothesis going in was
> [Y]. The actual result suggests [Z]. I concluded [specific inference] and [what you changed
> as a result]."

**What this shows:** Scientific rigor — you form hypotheses, test them, and update your beliefs.

---

### Recovery 7.4 — When a design decision was a mistake

**Template:**
> "That was a mistake. The cost was [quantified: N pts, N hours, N false results].
> The root cause was [specific: wrong assumption, overlooked edge case, silent failure].
> I fixed it by [specific fix]. Going forward, I would [process improvement to prevent recurrence]."

**What this shows:** Accountability, root cause analysis, learning from failure.

---

### Recovery 7.5 — When you over-claimed something

**Template:**
> "I overstated that. What I can actually claim is [precise, bounded version of the claim].
> The evidence for that is [specific: experiment N, score delta, log entry].
> The original claim was [incorrect/imprecise] because [specific reason]."

**What this shows:** Willingness to correct yourself, precision under pressure.

---

## Quick Threat Assessment Summary

| Threat area | Severity | Preparation status | Notes |
|-------------|----------|-------------------|-------|
| Score decomposition | 🔴 High | [ ] | Know exact per-track/per-metric breakdown cold |
| EMA ordering (why before limiter) | 🔴 High | [ ] | Know the experiment that confirmed it |
| Collision detection bug | 🔴 High | [ ] | Know how many results were corrupted, exact fix |
| "Optimized" claim precision | 🟡 Medium | [ ] | Use "best found under hill-climbing" |
| Stability analysis absence | 🟡 Medium | [ ] | Honest: empirical only, no formal proof |
| Reproducibility / score noise | 🟡 Medium | [ ] | Know noise range and how many verification runs |
| MPC / RL alternative | 🟡 Medium | [ ] | Have a specific, honest answer ready |
| Nearest-index failure mode | 🟡 Medium | [ ] | Know window size and failure behavior |
| One-file architecture | 🟢 Low | [ ] | Have the "functional modularity" answer ready |
| betaSpeed / betaHeading bugs | 🟢 Low | [ ] | Know the specific regression values |
