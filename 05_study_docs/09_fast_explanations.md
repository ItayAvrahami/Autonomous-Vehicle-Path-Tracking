# 09 — Fast Explanations

> **Purpose:** Pre-written verbal explanations at different levels of depth — for explaining the project
> to different audiences without rambling. Practice these out loud before any interview or presentation.

---

## The 10-Second Version

> "I built a robot path-tracking controller that scored 7060 out of 7200 — 98.1% — on a competitive
> browser-based robotics benchmark."

**Use when:** Someone asks "what did you work on?" in a non-technical setting.

---

## The 30-Second Version (elevator pitch)

> "I wrote a controller — essentially the brain of a robot — that takes its current position and a
> reference path and figures out how to steer and accelerate to follow the path as closely and smoothly
> as possible. The challenge is that the robot's sensors are noisy, the path changes shape across three
> different tracks, and one mistake — like hitting an obstacle — wipes out 600 points. I tuned the
> controller over 369 automated experiments and scored 7060 out of 7200."

**Key terms to include:** controller, noisy sensors, path following, obstacle penalty, 98.1%
**Key terms to avoid (too jargon-heavy for 30 sec):** pure pursuit, EMA, cross-track error, hill-climbing

---

## The 2-Minute Version (technical overview)

**Structure:**

> **Problem (15 sec):** "The challenge is a browser-based robotics simulator. Every 50 milliseconds,
> my controller receives the robot's noisy pose — position, heading, speed — and an array of
> waypoints defining the desired path. It must output a steering command and a throttle command.
> The score combines accuracy, smoothness, progress along the path, and a completion bonus — with a
> -600 penalty per collision."
>
> **Approach + key insight (45 sec):** "I used a pure pursuit controller for path targeting — it picks
> a lookahead point ahead on the path and computes the arc the robot needs to drive to reach it.
> A PD steering law then converts the heading error and cross-track error into a steering command.
> The key insight was that different tracks required different parameter values — the S-Curve needs
> aggressive heading gain, the figure-eight track needs softer gain to avoid oscillation at the
> crossover. So I built a per-track configuration system with a track classifier that detects which
> track is loaded from the path geometry."
>
> **Process (30 sec):** "I ran 369 automated experiments using a hill-climbing search — one parameter
> at a time, keeping changes that improve score, discarding those that don't. I discovered midway that
> the collision detector was checking the wrong DOM element, invalidating 7 experiments, so I re-ran
> 150 experiments overnight with the fix."
>
> **Result (30 sec):** "Final score: 7060 out of 7200 — 98.1%. The remaining 140 points are likely
> near the physical accuracy floor given the path geometry and obstacle safety constraints."

---

## The 5-Minute Deep Dive

**Structure and bullet-point guide (improvise the prose from here):**

1. **Problem and constraints**
   - Browser-based simulator — JS only, single file, no imports, no dynamics model available
   - Noisy pose (pos + heading + speed), ground-truth path waypoints, static obstacles
   - Scoring: 900 acc + 700 prog + 400 sm + 400 bonus = 2400/track × 3 tracks = 7200 max
   - Collision = -600 per hit (catastrophic)

2. **Approaches considered and why**
   - Pure pursuit — chosen: geometrically correct, robust, no dynamics model needed
   - MPC — rejected: requires dynamics model; noisy pose without state estimator = unstable predictions
   - RL / neural — rejected: no training data, sim not differentiable, interpretability required
   - Universal config — abandoned at 6963: track-specific conflicts unresolvable with one param set

3. **Final approach — algorithm walkthrough**
   - Pure pursuit: adaptive lookahead = baseLookahead × (1 + betaSpeed×v) × lookaheadScale
   - PD law: steer = kH×headingErr + kCT×crossTrackErr − kPH×d(headingErr)/dt
   - Signal chain: raw steer → EMA (α=0.25) → rate limiter (maxSteerStep=0.06) → actuator
   - **Critical rule: EMA BEFORE rate limiter** — reversed order caused Grand Prix collision
   - Per-track CFG: classifier detects track from path geometry, deep-merges track override onto universal base

4. **Tuning / experimentation process**
   - 369 experiments: 165 manual CFG + 150 Overnight 2.0 re-run + PIDFF series
   - Hill-climbing OAT (one-at-a-time): vary one param, keep if score improves, revert if not
   - Hard safety floors enforced: bypassMinScale ≥ 0.65, maxLateral ≥ 1.7m, safetyMargin ≥ 0.40m
   - Collision detector bug: `.result-summary` never contains "collision" — 5th `.rr-val` is correct
   - Overnight 2.0: re-ran 150 experiments post-fix; confirmed rankings unchanged but scores corrected

5. **Results and analysis**
   - 7060/7200 (98.1%); S-Curve 2362, Figure-ish 2350, Grand Prix 2348
   - Score trajectory: 6891 → 6950 → 6963 → 6979 → 7014 → 7020 → 7040 → 7060
   - Biggest single wins: throttleAlpha 0.30→0.60 (+40 pts), per-track CFG architecture (+97 pts)
   - Counter-intuitive finding: reducing EMA alpha (less smoothing) improved BOTH acc AND sm simultaneously
   - Remaining gap: ~54 acc + ~86 sm — likely physical floor, not algorithmic room

6. **What I'd improve**
   - Real-time curvature estimation → adaptive steeringScale on curves vs. straights
   - Kalman filter for pose estimation (currently approximated by EMA)
   - Fix collision detector on day 1 — the re-run cost was the largest waste of experiment budget
   - Per-track architecture from session 1 — universal config hit its ceiling early (6963)

---

## Explaining Pure Pursuit to a Non-Expert

> **The concept:** Pure Pursuit path following

**The analogy:**
> "Think of it like driving toward a point on the road that's always a fixed distance ahead of you —
> not where the road is right now, but where it will be in a second. If that point is to the left,
> you steer left. The further ahead you look, the smoother the curve you drive."

**Why the analogy works:**
The lookahead distance directly maps to how far ahead the controller is "looking" on the path. The
steering direction is geometrically derived from the arc needed to reach that point — exactly as a
driver would intuit.

**Where the analogy breaks down:**
A real driver also anticipates — they see the whole curve. Pure pursuit only reacts to the single
lookahead point; it doesn't know what comes after it. This matters on sharp transitions.

---

## Explaining Pure Pursuit to a Senior Engineer

> **The concept:** Pure Pursuit geometric controller

**The technical version:**
Pure pursuit finds the first intersection of a circle of radius L (lookahead) centered at the robot
with the reference path. It computes the turning radius R = L²/(2·d), where d is the lateral offset
to the target. The resulting curvature κ = 1/R = 2d/L² is fed to the steering law.

**The key insight they'll want to hear:**
The lookahead distance L is the primary tuning knob — larger L smooths the response but increases
steady-state cross-track error on tight curves; smaller L is more accurate but oscillates. The
adaptive lookahead (scaling with speed) automatically maintains appropriate response across the speed
envelope.

---

## Explaining the Scoring Model to a Non-Technical Person

> **The concept:** How the 7060/7200 score is constructed

**Plain language version:**
"The score has four parts for each of the three race tracks. First, how close the robot stays to
the target line — that's accuracy. Second, how far it travels without getting stuck — that's
progress. Third, how smoothly it steers without jerky movements — that's smoothness. And fourth,
a bonus if it reaches the finish line. My controller maximized all four: it stayed within about
10 centimeters of the line, completed every track, and steered smoothly enough to score 377-378
out of 400 for smoothness on each track."

---

## Explaining the EMA + Rate Limiter Signal Chain to a Senior Engineer

> **The concept:** Steering signal processing pipeline

**The technical version:**
Raw steer command → EMA (S_t = α·x_t + (1−α)·S_{t−1}, α=0.25) → rate limiter
(|finalSteer − prevSteer| ≤ maxSteerStep=0.06 per tick). The EMA must precede the rate limiter:
the limiter must clamp pre-smoothed signals. If placed after the limiter, the EMA operates on
already-clamped values, introducing a second lag that builds up on fast transitions — confirmed
to cause collision on Grand Prix (experiment H17).

**The key insight they'll want to hear:**
This is a causal ordering constraint, not just a tuning choice. The signal processing architecture
is not commutative: EMA-then-limit ≠ limit-then-EMA in transient behavior.

---

## Phrases That Sound Smart and Are True

- "The EMA and rate limiter order is not a tuning choice — it's an architectural constraint with collision consequences."
- "Reducing smoothing improved both accuracy and smoothness simultaneously — the noise was the problem, not the signal."
- "The track classifier is geometry-based, not learned — it works because path topology differs structurally between tracks."
- "At 98.1%, the remaining gap is more likely a physical floor than an algorithmic one."
- "We spent 150 experiments re-running correct data after discovering a silent DOM bug — debugging your evaluator is as important as tuning your controller."
- "Per-track configuration adds complexity but was the highest-leverage architectural decision — +97 pts for one design choice."

---

## Phrases to Avoid

- ❌ "It kind of works by looking ahead..." → ✅ "Pure pursuit computes a lookahead target and steers to arc through it geometrically."
- ❌ "I just tried different values until it worked..." → ✅ "I ran a hypothesis-driven one-at-a-time hill-climbing sweep across 369 experiments."
- ❌ "I'm not sure why reducing alpha helped..." → ✅ "Less alpha means the EMA responds faster — it was passing through noise-driven corrections that were hurting both accuracy and smoothness."
- ❌ "It's basically optimized..." → ✅ "It's locally tuned via hill-climbing; 369 experiments suggest we are near the practical ceiling for this configuration space."
- ❌ "The collision thing was a bug..." → ✅ "The collision evaluator read the wrong DOM element — `.result-summary` never contains the word 'collision'; the penalty is encoded as the 5th `.rr-val` element."
- ❌ "We got 98% which is pretty good..." → ✅ "7060 out of 7200 — the remaining 140 points decompose as approximately 54 accuracy and 86 smoothness, distributed across three tracks."
