# 06 — Interview Study Guide

> **Purpose:** Structured Q&A preparation for technical interviews and project defense.
> Each question is presented at multiple depths so you can calibrate your answer to the
> interviewer's level and follow-up pressure. The goal is fluency under pressure, not memorization.
>
> **How to use this file:**
> 1. Cover the answers. Read only the question.
> 2. Speak your answer out loud (30–90 sec target).
> 3. Uncover. Compare your answer to the deep answer and the common weak answer.
> 4. Drill any question where you hesitated, over-explained, or defaulted to vague claims.
> 5. Revisit the "what the interviewer is testing" field — it tells you what to prove.
>
> **Difficulty levels:**
> - 🟢 **Basic** — warm-up, framing, high-level understanding
> - 🟡 **Intermediate** — architecture, tradeoffs, mechanics
> - 🔴 **Advanced** — internals, failure modes, quantitative reasoning
> - ⚠️ **Trap** — questions designed to expose gaps, overstatements, or shallow understanding

---

## Section 1: System Overview

---

### Q1 🟢 What does this system do?

**Question:** Describe what your system does in two sentences.

**Short strong answer:**
<!-- One declarative sentence: what input goes in, what output comes out, what it enables. -->
<!-- Example template: "The system receives [X] and produces [Y] to achieve [Z]." -->

**Deep answer:**
<!-- 3–5 sentences. Mention: input format, processing pipeline, output format, scoring model,
     and any key constraint that shapes the design. Do not use bullet points. -->

**Intuitive explanation:**
<!-- Analogy or everyday mental model that a non-specialist could follow. -->

**Common weak answer:**
<!-- What a candidate says when they don't fully understand: vague, jargon-heavy,
     or failing to specify what input drives what output. -->
> "It's a robot controller that follows a path using PID."

**Likely follow-up attack:**
<!-- The sharpest question the interviewer will ask next if you give the weak answer. -->
> "What specifically is it optimizing? What is the scoring formula?"

**What the interviewer is testing:**
<!-- The implicit goal of this question beyond surface comprehension. -->
> Whether you can define the system boundary clearly. Can you state inputs, outputs, and objective precisely?

---

### Q2 🟢 How did you measure success?

**Question:** How did you know whether a change improved the system?

**Short strong answer:**

**Deep answer:**

**Intuitive explanation:**

**Common weak answer:**
> "I ran experiments and checked if the score went up."

**Likely follow-up attack:**
> "How did you handle noise in the score? How many runs per experiment did you do?"

**What the interviewer is testing:**
> Experimental rigor. Do you understand the difference between signal and noise in an optimization loop?

---

### Q3 🟡 Walk me through the end-to-end pipeline.

**Question:** From the moment your controller receives data, what happens step by step?

**Short strong answer:**
<!-- 4–6 steps, one clause each. No formulas needed here — just the conceptual sequence. -->

**Deep answer:**
<!-- Name every transformation in order. Mention: pose filtering, track classification,
     CFG override, nearest index, lookahead computation, obstacle state machine,
     steering law, throttle law, EMA + rate limiting, output clamp. -->

**Intuitive explanation:**
<!-- Frame as: "First the system figures out where it is, then where it wants to go,
     then how hard to turn." -->

**Common weak answer:**
> "It computes a steering angle and a throttle command based on the path."

**Likely follow-up attack:**
> "What happens first — filtering or path search? Why does that order matter?"

**What the interviewer is testing:**
> Whether you understand the processing order and can reason about why each step precedes the next.

---

## Section 2: Control Theory and Algorithms

---

### Q4 🟡 How does pure pursuit work and why did you use it?

**Question:** Explain the pure pursuit algorithm. Why did you choose it over alternatives?

**Short strong answer:**
<!-- 2 sentences: geometric principle, and why it fits this problem. -->

**Deep answer:**
<!-- Cover: lookahead point computation (nearest index + cumulative arc length),
     heading error formula (atan2 to target), the proportional steering law.
     Then: why PP over PID-only (path curvature is implicit in the geometric target,
     not in an error signal), why not MPC (requires dynamics model, hard to tune with noisy inputs). -->

**Intuitive explanation:**
<!-- "Like a driver who always steers toward a point a fixed distance ahead on the road." -->

**Common weak answer:**
> "Pure pursuit computes a circle that passes through the lookahead point."

**Likely follow-up attack:**
> "What is the lookahead distance and how did you choose it? What happens if it's too short? Too long?"

**What the interviewer is testing:**
> Depth of understanding of the core algorithm, not just its name.

---

### Q5 🟡 What is the role of EMA filtering in your controller?

**Question:** Why do you filter pose inputs? What does the EMA do and what are the tradeoffs?

**Short strong answer:**

**Deep answer:**
<!-- Cover: the EMA formula, what "alpha" controls, what happens at alpha=1 (no filtering)
     and alpha→0 (static — useless), the tradeoff between noise rejection and lag,
     why too much smoothing on heading caused a score crash (betaHeading=0.22 example),
     and the discovery that less smoothing (lower alpha on steering EMA) improved BOTH
     accuracy and smoothness simultaneously. -->

**Intuitive explanation:**

**Common weak answer:**
> "EMA removes noise from the sensor signal."

**Likely follow-up attack:**
> "How did you choose the alpha value? What happened when you set it too high? Too low?"

**What the interviewer is testing:**
> Whether you understand the lag-vs-smoothing tradeoff and have concrete examples of it mattering.

---

### Q6 🔴 Why does EMA need to come BEFORE the rate limiter, not after?

**Question:** You have both an EMA filter and a rate limiter on the steering output. Explain the correct order and why the other order is wrong.

**Short strong answer:**

**Deep answer:**
<!-- The rate limiter caps the CHANGE per tick. If you rate-limit first, then EMA:
     the limiter caps a raw, noisy command; the EMA then smooths the capped value,
     but the raw peaks were already cut. If you EMA first, then rate-limit:
     the EMA reduces noise before the limiter sees the signal, so the limiter only
     caps the residual jitter — which is small. In the wrong order, slow maneuvers
     work fine but fast transitions are over-damped → robot cannot track tight curves
     fast enough → collision. Confirmed experimentally: 2nd-EMA-post-limiter
     caused a collision on Grand Prix. -->

**Intuitive explanation:**

**Common weak answer:**
> "The order probably doesn't matter much."

**Likely follow-up attack:**
> "What actually happened when you had it in the wrong order? Can you quantify the effect?"

**What the interviewer is testing:**
> Whether you understand signal processing pipeline ordering, and whether you discovered it
> through reasoning or through a painful experiment.

---

### Q7 🔴 What is the derivative term in your steering law and what does it prevent?

**Question:** You have a P term and a D term in your steering controller. What does each do? When does the D term help and when can it hurt?

**Short strong answer:**

**Deep answer:**
<!-- P term (kH): proportional to heading error — corrects current offset.
     D term (kPH): proportional to derivative of heading error — damps oscillation.
     When heading error is converging (robot is already correcting), D term reduces
     the correction, preventing overshoot. When heading error is static or diverging,
     D term is near zero and P carries the load.
     D can hurt when heading error is noisy (D amplifies noise → chattering).
     This is why EMA filtering on heading comes first. Unfiltered D = derivative kick on
     every noise spike. -->

**Intuitive explanation:**
<!-- "P is what makes you steer toward the target. D is what makes you ease off
     the wheel when you're already turning the right way." -->

**Common weak answer:**
> "D term reduces oscillation."

**Likely follow-up attack:**
> "What value did you tune kPH to? What happened at higher and lower values?"

**What the interviewer is testing:**
> Whether you understand PD/PID control at a mechanistic level, not just at the conceptual level.

---

### Q8 🔴 How does your lookahead distance adapt to speed, and why?

**Question:** Describe your adaptive lookahead formula. Why is it speed-dependent? What are the limits?

**Short strong answer:**

**Deep answer:**
<!-- formula: lookaheadEff = lookaheadMin + kLookSpeed * speed
     At speed=0: lookaheadEff = lookaheadMin (minimum visual horizon)
     At speed=6 (max): lookaheadEff = lookaheadMin + kLookSpeed * 6
     Why speed-dependent: at high speed the robot needs more lead time to start turning
     before reaching a curve. At low speed it can track tightly.
     Key quantitative insight: at max speed, lookaheadMax is never reached — the effective
     lookahead is well below it. Attempted to make it curvature-dependent too (kCurv);
     result was -141 pts because pure pursuit geometry actually needs LONGER lookahead on
     curves, not shorter (counter-intuitive to most candidates). -->

**Intuitive explanation:**

**Common weak answer:**
> "Longer lookahead at higher speeds because the robot moves further per tick."

**Likely follow-up attack:**
> "You said curvature-adaptive lookahead failed. Why? What does pure pursuit geometry predict?" 

**What the interviewer is testing:**
> Quantitative fluency and ability to explain non-obvious results (curvature→lookahead).

---

## Section 3: Architecture and Decisions

---

### Q9 🟡 Why does your controller have per-track configuration?

**Question:** You have separate configurations per track. Why? What would happen with a single config?

**Short strong answer:**

**Deep answer:**
<!-- The 3 tracks have conflicting optima: kH=1.60 is best for S-Curve,
     kH=1.30 is best for Figure-ish, kH=1.45 for Grand Prix.
     No single value satisfies all three. The alternative — a single "safe" middle value —
     loses ~50–80 pts relative to per-track tuning. Per-track CFG with a deep-merge
     architecture allows each track to override only what is different without duplicating
     the full configuration. The track is classified once per call from path geometry
     (loop detection + bowtie heuristic) and the correct CFG is applied before any control
     computation runs. -->

**Intuitive explanation:**

**Common weak answer:**
> "Each track is different so it needs different parameters."

**Likely follow-up attack:**
> "How is the track detected? What if the classifier is wrong? What is the fallback?"

**What the interviewer is testing:**
> Whether you can justify the architecture decision quantitatively, not just qualitatively.

---

### Q10 🟡 How did you classify which track you were on?

**Question:** Describe your track classification algorithm. What edge cases did you encounter?

**Short strong answer:**

**Deep answer:**
<!-- Step 1: pathIsLoop — is the closure distance between path[0] and path[-1] below a threshold?
     Step 2: isLoop8 — does any non-terminal segment pass within 2.5m of path[0]?
     If !pathIsLoop → S-Curve. If pathIsLoop && isLoop8 → Figure-ish. If pathIsLoop && !isLoop8 → Grand Prix.
     Edge case: Figure-ish start ≈ end (closure distance small), which also triggered pathIsLoop.
     Without isLoop8, Figure-ish was classified as Grand Prix (similar loop structure).
     isLoop8 catches the bowtie crossing that is unique to Figure-ish.
     Another edge case: near the path end on Figure-ish, nearestIndex fraction check
     (> len*0.5) was too conservative → terminal stop never armed → completion bonus lost.
     Fixed to nearestIndex >= len-3. -->

**Intuitive explanation:**

**Common weak answer:**
> "I checked if the path loops back to the start."

**Likely follow-up attack:**
> "Figure-ish also loops back. How do you distinguish it from Grand Prix?"

**What the interviewer is testing:**
> Precision in algorithm description and awareness of edge cases.

---

### Q11 🟡 Why did you use hill-climbing instead of a global optimization method?

**Question:** You ran 300+ one-parameter-at-a-time experiments. Why not use Bayesian optimization, genetic algorithms, or grid search?

**Short strong answer:**

**Deep answer:**
<!-- 1. Many parameters are near hard safety floors — any algorithm that proposes
        values below those floors would cause collisions (-600 each) and pollute
        the evaluation signal.
     2. The parameter space has weak interactions — most gains were achievable
        by changing one parameter at a time. Multi-dim search would have been slower
        to verify safely.
     3. The scoring function has noise (~5-10 pts per run). A single-param sweep
        is easier to interpret than multi-param noise.
     4. The simulator is deterministic given the same seed — but the browser DOM
        approach introduced measurement error (timing, rounding). Repeatable
        single-param experiments were more trustworthy.
     5. Automation was built to run single-param sweeps with safety checks;
        global optimizers would have needed a safe exploration wrapper. -->

**Intuitive explanation:**

**Common weak answer:**
> "It was easier to implement."

**Likely follow-up attack:**
> "What score do you think you left on the table by not using a smarter search?"

**What the interviewer is testing:**
> Methodological awareness. Can you articulate the tradeoff between search efficiency and safety?

---

### Q12 🔴 What was the biggest single improvement and what caused it?

**Question:** Of all the changes you made, which one had the largest positive effect? Why did it work?

**Short strong answer:**

**Deep answer:**
<!-- FILL with actual best experiment result: what parameter changed, from what to what,
     and what the score gain was. Then explain the mechanism: why did that parameter
     change improve accuracy and/or smoothness? Connect to theory. -->

**Intuitive explanation:**

**Common weak answer:**
> "I tuned a bunch of parameters and the score improved."

**Likely follow-up attack:**
> "Show me the experiment log. What was the score before and after?"

**What the interviewer is testing:**
> Whether you have a specific, evidence-based answer. Vagueness here is a red flag.

---

## Section 4: Failures, Bugs, and Lessons

---

### Q13 🔴 Describe the most critical bug you encountered. How did you find it?

**Question:** What is the most serious bug in this project? How did it manifest, how did you discover it, and what did you fix?

**Short strong answer:**

**Deep answer:**
<!-- Template: describe the collision detection bug or any other confirmed hard bug.
     Structure: (1) what the code was supposed to do, (2) what it actually did,
     (3) how long it went undetected, (4) the observable symptom that revealed it,
     (5) the root cause, (6) the fix, (7) how many results were affected.
     Critical detail: explain WHY the bug was silent (no crash, no obvious error). -->

**Intuitive explanation:**

**Common weak answer:**
> "I had a bug where the robot crashed sometimes."

**Likely follow-up attack:**
> "How many experiments were affected before you found it? Were any of your KEEPs invalid?"

**What the interviewer is testing:**
> Integrity and debugging rigor. Did you discard corrupted results? Do you understand silent failures?

---

### Q14 🔴 What would you implement next if you had more time?

**Question:** What is the next most valuable improvement that you did not implement? Why didn't you implement it?

**Short strong answer:**

**Deep answer:**
<!-- FILL with future_upgrades.md best items. Structure:
     (1) what the feature is, (2) the theoretical reason it would help,
     (3) how you would implement it, (4) what the risk or difficulty is,
     (5) why it was not implemented (time, complexity, risk of regression).
     Be honest about the reason — "we ran out of time" is fine if true. -->

**Intuitive explanation:**

**Common weak answer:**
> "I would add machine learning."

**Likely follow-up attack:**
> "What specifically would you train? What would be the training signal? How would you avoid overfitting to the 3 known tracks?"

**What the interviewer is testing:**
> Realistic engineering judgment. Can you identify the highest-leverage next step with a concrete plan?

---

### Q15 ⚠️ TRAP — "Your score is 98%. Where is the remaining 2%?"

**Question:** You scored 7060 out of 7200. What are the 140 missing points and why couldn't you recover them?

**Short strong answer:**
<!-- You MUST know this breakdown exactly. "I don't know" is fatal here. -->

**Deep answer:**
<!-- Template: decompose the gap by track and component (accuracy, smoothness, progress, bonus).
     State which components are maxed and which have room. Explain what constraints prevent
     recovery: geometric limits (obstacle bypass), parameter conflict between tracks,
     or diminishing returns in a narrow plateau. If any part of the gap is "unknown cause",
     say so honestly rather than fabricating a root cause. -->

**Intuitive explanation:**

**Common weak answer:**
> "We were close to the maximum and couldn't find further improvements."

**Likely follow-up attack:**
> "Which specific track and metric accounts for the gap? What did you try?"

**What the interviewer is testing:**
> Quantitative accountability. You claimed a score — you must be able to explain every component of it.

---

### Q16 ⚠️ TRAP — "Why didn't you use a neural network / RL?"

**Question:** This is a control problem. Why didn't you use reinforcement learning or a learned policy?

**Short strong answer:**

**Deep answer:**
<!-- Honest answer structure:
     (1) The constraint: the scoring API is a browser simulator — not a gym environment.
         RL requires thousands of training episodes; each episode takes ~30 sec. Not feasible.
     (2) The alternative was model-free hill-climbing — which also does not require a dynamics model.
     (3) The gains from hill-climbing (baseline → 7060) left only 140 pts on the table.
         RL would need to beat that at significantly higher engineering cost.
     (4) Pure pursuit + PD is interpretable, debuggable, and safe. RL policies are black boxes
         that cannot easily satisfy the hard safety floors (collision = -600 per hit).
     If RL was not even considered, say so: "RL was not in scope for this challenge.
     The classical approach achieved 98.1% with full interpretability." -->

**Intuitive explanation:**

**Common weak answer:**
> "It's too complex to implement."

**Likely follow-up attack:**
> "What if you had a year? Would RL beat your current approach? Why or why not?"

**What the interviewer is testing:**
> Intellectual honesty about scope decisions. Can you defend classical control without
> dismissing modern methods?

---

### Q17 ⚠️ TRAP — "How do you know your results are reproducible?"

**Question:** You report a final score of [X]. How do you know it's reproducible? What could cause it to vary?

**Short strong answer:**

**Deep answer:**
<!-- Cover: simulator determinism (same seed = same result), but also: browser DOM timing,
     Python runner stability, Chromium port conflicts, and the ±5–10 pt natural score noise
     that was observed across repeated runs of the same config. State how many times the
     final score was verified. If it was verified only once, say so. -->

**Intuitive explanation:**

**Common weak answer:**
> "The simulator is deterministic so the score is always the same."

**Likely follow-up attack:**
> "You mentioned score noise of ±5–10 pts. How do you know your best experiment wasn't a lucky outlier?"

**What the interviewer is testing:**
> Statistical awareness. Do you understand measurement error in your own evaluation pipeline?

---

## Section 5: Theory and Concepts

---

### Q18 🟡 What is cross-track error and how does it differ from heading error?

**Question:** Define both errors. Which one is more important to minimize and why?

**Short strong answer:**

**Deep answer:**

**Intuitive explanation:**

**Common weak answer:**
> "Cross-track error is how far you are from the path."

**Likely follow-up attack:**
> "At zero cross-track error, can heading error still be nonzero? What does that mean for control?"

**What the interviewer is testing:**
> Ability to reason about the geometry of path tracking.

---

### Q19 🟡 What is a rate limiter and why would you apply it to a steering command?

**Question:** Explain what a rate limiter does. What would happen without one?

**Short strong answer:**

**Deep answer:**

**Intuitive explanation:**

**Common weak answer:**
> "It prevents the steering from changing too fast."

**Likely follow-up attack:**
> "What is the risk of setting the rate limit too tight? Too loose?"

**What the interviewer is testing:**
> Understanding of actuator constraints and stability tradeoffs.

---

### Q20 🔴 What is the difference between a filter lag and a control lag, and why does it matter?

**Question:** You apply EMA filtering on inputs and on outputs. What is the difference between the lag they introduce and how each affects control performance?

**Short strong answer:**

**Deep answer:**
<!-- Input filter lag (on pose): delays the state estimate. The controller acts on a
     past position. Too much lag → robot thinks it is ahead of where it is → late corrections.
     Output filter lag (on steering command): delays the actuator response. Too much lag →
     robot cannot track fast curves. Both reduce effective control bandwidth.
     The difference: input lag corrupts the error signal, output lag corrupts the correction signal.
     Key insight: both are fundamentally the same problem (bandwidth reduction), but they
     compound. Having heavy input EMA AND heavy output EMA double-reduces the bandwidth.
     This is why betaHeading=0.22 (heavy input filter on heading) caused a large accuracy drop:
     it combined with the already-present output EMA. -->

**Intuitive explanation:**

**Common weak answer:**
> "Both slow things down."

**Likely follow-up attack:**
> "Given that you have two EMAs in series, how would you compute the effective bandwidth of the chain?"

**What the interviewer is testing:**
> Signal processing depth and ability to reason about cascaded filters.

---

## Quick-Reference Answer Checklist

> Before any interview, tick each box. If you cannot answer it in 60 seconds, re-read the section.

- [ ] Q1 — System definition (inputs, outputs, objective)
- [ ] Q3 — End-to-end pipeline in order
- [ ] Q4 — Pure pursuit: geometry and lookahead
- [ ] Q5 — EMA: formula, alpha, lag tradeoff
- [ ] Q6 — EMA before rate limiter: why and what breaks
- [ ] Q7 — P vs D term: mechanism and failure mode
- [ ] Q9 — Per-track CFG: why and how
- [ ] Q10 — Track classification: algorithm and edge cases
- [ ] Q12 — Biggest gain: exact experiment, mechanism
- [ ] Q13 — Critical bug: full description, root cause, fix
- [ ] Q15 — Score gap: exact breakdown, why not recovered
- [ ] Q16 — Why not RL: honest, specific, not dismissive
- [ ] Q17 — Reproducibility: what varies, how many verification runs
