# 05 — Lessons Learned

> **Purpose:** Honest post-mortem. What went wrong, what was surprising, what cost time,
> and what you would do differently. This document makes future projects better and demonstrates
> engineering maturity in interviews.

---

## What Worked Well

### 1. Reducing steering EMA alpha improved BOTH accuracy AND smoothness simultaneously
**What:** Changing alphaOffset from -0.085 to -0.10 (effective alpha 0.35→0.25) added +19 pts.
**Why it worked:** The noise in the pose signal was causing the controller to make small corrections
that appeared as steering jitter. Less smoothing on the command means: fewer micro-corrections,
lower jerk, AND better average position because the controller stops chasing noise.
**Transferable principle:** In a noisy control loop, excessive responsiveness amplifies noise.
Sometimes the best path-tracking improvement is reducing the signal-to-command gain, not increasing it.

### 2. Responsive throttle + smooth steering are synergistic — tune them together
**What:** throttleAlpha 0.30→0.60 added +40 pts. Combined with the alpha change, total +59 pts.
**Why it worked:** Faster speed adaptation on curves reduces lateral deviation. The steering
did not need to correct as aggressively when speed was already appropriate for the curve.
**Transferable principle:** In coupled systems, two individually mediocre improvements can
be synergistic when combined. Always verify the combo, not just each element.

### 3. Automated overnight runner with safety checks
**What:** The Playwright-based `rerun_fgp.py` runner allowed 150 experiments per overnight run
with automatic KEEP/REJECT evaluation, git commit on KEEP, and CFG rollback on REJECT.
**Why it worked:** Eliminated human error in apply/revert cycles. Allowed sleeping while
experiments ran. Each experiment was evaluated identically.
**Transferable principle:** Automate the eval loop as early as possible. Manual eval creates
inconsistency and fatigue errors. The collision detection bug notwithstanding, the automation
gave 150 clean experiments in one overnight session.

### 4. Per-track CFG architecture as a principled way to handle conflicting optima
**What:** Three tracks have incompatible parameter optima (kH=1.60 for S-Curve, 1.25 for Figure-ish).
A deep-merge architecture applied per-track overrides on top of a universal base config.
**Why it worked:** Each parameter can be optimal for its track without affecting others.
The unknown-track fallback (CFG_UNIVERSAL_BEST) provides a safe baseline.
**Transferable principle:** When a system must operate in multiple qualitatively different modes,
per-mode configuration with a principled merge strategy scales better than a single adaptive config.

### 5. Hill-climbing with safety floors as the search strategy
**What:** One-at-a-time parameter search, promoting only changes above +10 pts with no collision.
**Why it worked:** Safety floors (bypassMinScale, maxLateralFromPath, safetyMargin) define a
hard constraint boundary. Global optimizers propose values below these floors, generating -600
penalties that corrupt the search signal. Hill-climbing stays near the safe region.
**Transferable principle:** When the objective function has dangerous discontinuities (cliff edges
that mean -600), conservative local search is more reliable than global search.

---

## What Failed and Why

### 1. Collision detection silent failure (MOST EXPENSIVE)
**What was tried:** Checking `.result-summary` DOM text for the word "collision" to detect hits.
**What happened:** That element always says "Run finished after 30.0s | Reason: path completed."
It never contains "collision." The real penalty (-600) appears as a 5th `.rr-val` DOM element.
Python recomputed total = acc+prog+smooth+bonus, ignoring the JS total which included -600.
**Root cause:** DOM element assumption was never verified against a real collision. The bug was
structural — the same wrong element was checked in every run.
**Time cost:** ~7 false KEEP experiments accepted; entire Overnight 2.0 (150 experiments) re-run
to re-validate from a clean baseline. Estimated 12+ hours of machine time wasted.
**What I'd do instead:** On day 1, deliberately trigger a collision and print ALL DOM elements.
Write a validator that fails loudly if the score structure is unexpected. Never assume DOM layout.

### 2. curvature-adaptive lookahead — opposite direction from expectation
**What was tried:** kCurv=2.0 to reduce lookahead distance on tight curves (expected: tighter tracking).
**What happened:** -141 pts on accuracy. Not a marginal regression — a large crash.
**Root cause:** Pure pursuit geometry requires LONGER lookahead on curves to maintain a smooth arc.
Shorter lookahead on a tight curve places the target point also on the curve → the heading error
is large → steering oscillates. Counter-intuitive, but geometrically correct.
**Time cost:** 1 experiment to discover, significant time to understand the mechanism.
**What I'd do instead:** Derive the pure pursuit stability condition analytically before testing
parameter directions. The minimum stable lookahead on a curve of radius R is proportional to R —
reducing it below that threshold guarantees oscillation.

### 3. Figure-ish terminalMode permanently disabled (silent failure for ~150 experiments)
**What was tried:** Terminal stop logic using `!pathIsLoop` as the eligibility condition.
**What happened:** Figure-ish start ≈ end (closure distance small) → `pathIsLoop=TRUE` → terminal
stop permanently disabled → robot never stopped → completion bonus never triggered.
Additionally, the `if (pathIsLoop)` block reset `finalHold.active=false` every tick — so even
if terminal mode had been manually enabled, it would have been cancelled immediately.
**Root cause:** Geometric condition (closure distance) was not sufficient to distinguish Figure-ish
from Grand Prix as a "loop" track. The `isLoop8` bowtie heuristic was needed.
**Time cost:** Completion bonus (400 pts) was lost for all Figure-ish experiments until Session 4.
Score 6891→6950 all ran without the bonus. The fix recovered +11 pts.
**What I'd do instead:** Test terminal stop behavior explicitly before running experiments. Watch
the simulator visually for 10 seconds at the end of a Figure-ish run. If the robot doesn't stop,
the terminal logic is broken.

### 4. betaSpeed applied globally or on S-Curve
**What was tried:** betaSpeed=0.08 added to CFG_TRACK_OVERRIDES[0] (S-Curve) by accident.
**What happened:** S-Curve acc 872→789 (-83 pts). Catastrophic. Took one session to diagnose.
**Root cause:** The parameter was added during a code refactor to the wrong track override block.
It was not caught in a unit test because there are no unit tests.
**Time cost:** One session (dozens of experiments) running against a broken S-Curve baseline.
**What I'd do instead:** After any code change that touches CFG_TRACK_OVERRIDES, run a quick
smoke test (1 experiment per track) before launching an overnight run.

---

## Surprises

| Expectation | Reality | Why the gap existed |
|-------------|---------|---------------------|
| Shorter lookahead on curves → tighter tracking | Shorter lookahead → oscillation → -141 pts | Pure pursuit arc geometry: minimum lookahead ∝ curve radius |
| More smoothing → better smoothness score | Too much smoothing → lag → accuracy crash (betaHeading=0.22 → -136 pts) | Smoothness score measures steering command variance, not path smoothness — lag causes large corrections |
| Global optimizer would find better params than hill-climbing | Hill-climbing reached 98.1% ceiling — exhausted all directions | Safety floors make global search unsafe; weak parameter interactions make hill-climbing near-optimal |
| Collision detection would be reliable | Silent failure for ~150 experiments — all collisions missed | DOM structure differs from API documentation; 5th `.rr-val` element was never documented |
| Score = `.result-score` DOM element | `.result-score` is capped at 2000; real score = sum of `.rr-val` elements | Simulator uses the visual display element for UI, not for machine reading |
| Obstacle bypass params had room to tighten | Every reduction in safetyMargin/bypassMinScale caused collision | Obstacle radius + robot width define a physical minimum that cannot be designed around |
| Progress and completion bonus had room to improve | Both maxed at 700+400 per track — never regressed after Session 1 | Progress is distance-based; with functional path following it saturates quickly |

---

## Time Sinks

| Activity | Time spent | Value gained | Better approach |
|----------|-----------|--------------|-----------------| 
| Re-running 150 experiments in Overnight 2.0 after collision bug fix | ~12 hrs machine time | Corrected 7 false KEEPs; confirmed real baseline at 7040 | Fix collision detector on day 1 — run the re-validation once |
| Manual score verification after S-Curve betaSpeed accident | ~1 session | Identified and reverted one parameter mistake | Smoke test (1 exp/track) after every code change |
| forwardWindow/backWindow batch (15 experiments, 0 KEEPs) | ~3 hrs | Confirmed forwardWindow=15 is optimal; ruled out a direction | Could have been ruled out with 3 experiments rather than 15 |
| Diagnosing Figure-ish terminalMode bug | ~1 session | +11 pts once fixed | Visual check of simulator at run end before running overnight experiments |
| betaHeading exploration (all directions rejected) | ~20 experiments | Locked parameter | betaHeading interacts with alphaOffset — should have been tried last |

---

## Technical Debt Introduced

1. **Single 700-line JavaScript file** — The submission format requires one file. All functions,
   constants, and state are global. No tests, no modules. Fine for a challenge; not maintainable.

2. **CFG_TRACK_OVERRIDES is manually maintained** — Any new track requires manual analysis of path
   geometry, manual parameter sweeps, and manual JSON entry. No automated per-track optimization.

3. **Collision detection relies on DOM structure** — The `vals.length > 4` check depends on the
   simulator's DOM layout never changing. If the UI is updated, the collision detector breaks silently again.

4. **Score noise not formally characterized** — The ±5-10 pt run-to-run variance was observed
   empirically but never measured with a controlled experiment (N repeated runs of same config).
   The noise model is informal.

5. **No regression test suite** — Any code change could silently break any track. The only test
   is a full 3-track run, which takes ~90 seconds.

---

## Process Lessons

- **On experimentation:** Automate the eval loop before running more than 20 manual experiments.
  The collision detection bug demonstrates that manual eval introduces inconsistency — the same
  bug would have been caught after 1 automated run if the validator had been tested against a collision.

- **On debugging:** Silent failures are the worst class of bug. Always verify that your failure
  detector actually fires on a real failure. Deliberately trigger a collision in session 1 and
  confirm the detector catches it. Then run experiments.

- **On tool choices:** Playwright + Python for browser automation was powerful but fragile.
  DOM element names can change; timing issues caused intermittent score-reading failures.
  A more robust approach would be a retry loop with score validation on every read.

- **On scope management:** The hill-climbing search plateau (165 experiments, 0 KEEPs on FW batch)
  was a clear signal to stop CFG tuning and shift to code-level changes. Declaring a plateau
  earlier would have freed time for the PIDFF / MPC ideas that were deferred.

---

## What I Would Do Differently

### From day one:
1. Build the collision detector first — trigger a real collision, verify the detector catches it,
   then lock it. Never run an experiment without a verified collision detector.
2. Build per-track CFG architecture from day 1 — the universal config plateau at 6963 was
   predictable. Tracks with different geometry need different parameters.

### In the middle:
1. Smoke test (1 run per track) after every code change before any overnight run. The betaSpeed
   accident cost a full session.
2. Declare parameter plateau earlier — after 15 consecutive failed experiments in a region,
   move to a different parameter or a code-level change rather than running 30 more.

### At the end:
1. Implement the PIDFF (feed-forward) controller that was deferred. The I-term would have
   addressed the remaining accuracy gap more effectively than further CFG tweaking.
2. Run a formal reproducibility check — N=5 repeated runs of the final config — to quantify
   the noise floor and confirm the final score is above it with high confidence.

---

## Transferable Takeaways

1. **"Verify your failure detector before trusting your results."** Silent failures corrupt every
   experiment that follows them. Build a test that deliberately triggers the failure mode and
   confirms the detector catches it — before running any real experiments.

2. **"The intuitive direction in a control parameter is not always the safe direction."** Shorter
   lookahead, more smoothing, tighter obstacle bypass — all seemed correct; all caused regressions
   or collisions. Derive the physics first, then test.

3. **"Automate early, with validation."** Manual evaluation introduces inconsistency. Automated
   evaluation that is wrong is worse than manual evaluation. Automate with a verified validator.

4. **"Per-mode configuration scales; universal tuning plateaus."** When a system must operate in
   multiple qualitatively different regimes, per-regime specialization always beats a single
   compromise. Build the architecture for it from the start.

5. **"A plateau is signal, not noise."** When hill-climbing produces 0 KEEPs across 15+ experiments
   in all directions, the current representation has hit its ceiling. The right response is to change
   the representation (code-level changes, different algorithm) — not to run 30 more experiments.
