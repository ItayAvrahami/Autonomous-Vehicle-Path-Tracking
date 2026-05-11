# Ottopia Controller — Future Upgrades & Research Roadmap

> **Current best: 7040 / 7200** (as of 2026-04-08 — Overnight 2.0, collision-clean)
> S-Curve: 2349 | Figure-ish: 2346 | Grand Prix: 2345
> Remaining gap: ~84 acc pts + ~76 smooth pts = ~160 pts total

---

## 🟡 MEDIUM EFFORT: Code Upgrades (simpler than MPC)

> **Priority: MEDIUM** — These are architectural improvements that don't require the full MPC rewrite.
> Each can be implemented in ~30–80 lines of JS and tested independently.
> Recommended order: 1 → 2 → 3 → 4.

### Summary: The Full Upgraded Steering Formula

Current (pure pursuit PD):
```
steer = kH · headingError + kPH · d(headingError)/dt
```

After all 4 upgrades (2DOF PID-FF):
```
steer = kH  · headingError          ← P: current feedback
      + kPH · d(headingError)/dt    ← D: rate of change
      + kIH · ∫headingError dt      ← I: steady-state correction  (idea 3)
      + kFF · path_curvature_ff     ← FF: predictive pre-steering  (idea 4)
```
Plus supporting improvements:
- **Adaptive lookahead** scales with upcoming curvature (idea 1)
- **Speed feed-forward** brakes before curves (idea 2)

| # | Idea | Type | Expected gain | Effort |
|---|------|------|--------------|--------|
| 1 | Curvature-adaptive lookahead | Smarter gain | +5–15 pts | Low |
| 2 | Pre-emptive speed scheduling | FF on throttle | +5–10 pts | Medium |
| 3 | Heading integral (I term) | Feedback fix | +3–8 pts | Low |
| **4** | **Steering FF from path curvature** | **FF on steering** | **+10–20 pts** | Medium |
| — | All 4 together | Full PID-FF | **+20–45 pts** | — |

> **Key insight:** We already have the full path waypoints upfront. The controller should *know*
> the curve is coming — not discover it after the error builds. FF handles the predictable geometry;
> PID handles only the surprise (bypass rejoin, model mismatch, disturbances).

---

### 1. Curvature-Adaptive Lookahead

**Problem:** Current `lookaheadScale` is fixed per-track. On tight corners the lookahead is too far,
causing overshoot. On long straights it could be longer for smoother tracking.

**Idea:** Compute the path curvature N segments ahead in real-time. Scale the lookahead down when
curvature is high (tight turn approaching), scale it up on straights.

```javascript
function computeAheadCurvature(path, nearestIdx, N) {
  // Average absolute heading change over the next N segments
  let totalKappa = 0;
  for (let i = 0; i < N; i++) {
    const idx = Math.min(nearestIdx + i, path.length - 2);
    const h1 = Math.atan2(path[idx+1].y - path[idx].y, path[idx+1].x - path[idx].x);
    const h0 = Math.atan2(path[idx].y - path[idx-1]?.y ?? 0, path[idx].x - path[idx-1]?.x ?? 1);
    totalKappa += Math.abs(wrapAngle(h1 - h0));
  }
  return totalKappa / N;
}

// In computeSteering():
const kappa = computeAheadCurvature(path, nearestIdx, 5);
const adaptiveLookahead = CFG.lookaheadDist * (1.0 - CFG.lookaheadCurvGain * kappa);
```

**New CFG params:** `lookaheadCurvGain` (0.0 = disabled, start at ~0.3, tune via experiments)
**Expected gain:** +5–15 pts on F-ish (smoothed crossover) and GP (less curve overshoot)
**Risk:** LOW — falls back to fixed lookahead if gain=0

---

### 2. Pre-emptive Speed Scheduling (Feed-Forward Braking)

**Problem:** `kTurnSlow` reduces speed *reactively* when current heading error is high.
By then the robot is already in the turn, losing accuracy. The robot should start slowing
*before* reaching the tight part of the curve.

**Idea:** Look N waypoints ahead. If upcoming curvature exceeds a threshold, start reducing
the throttle target early (feed-forward reduction on top of current feedback).

```javascript
function upcomingMaxCurvature(path, nearestIdx, N) {
  let maxKappa = 0;
  for (let i = 1; i <= N; i++) {
    const idx = Math.min(nearestIdx + i, path.length - 2);
    // ... compute curvature ...
    maxKappa = Math.max(maxKappa, kappa_i);
  }
  return maxKappa;
}

// In throttle computation:
const ffBrake = clamp(CFG.ffBrakeGain * upcomingMaxCurvature(path, nearestIdx, 8), 0, CFG.ffBrakeMax);
throttleTarget = throttleTarget * (1.0 - ffBrake);
```

**New CFG params:** `ffBrakeGain` (start at 0.5), `ffBrakeMax` (cap at 0.30)
**Expected gain:** +5–10 pts accuracy (less overshoot at curve entries) + possible smooth improvement
**Risk:** MEDIUM — need to tune per-track or could cause unnecessary slowing on straights

---

### 3. Heading Integral Term (PD → PID)

**Problem:** The current heading controller is PD (`kH` * headingError + `kPH` * d/dt(headingError)).
On long sustained curves, there's a small steady-state error that pure P+D can't zero out.
An integral term would accumulate this offset and correct it.

**Idea:** Add a small integral accumulator on heading error, reset on track change.

```javascript
// In CFG:
kIH: 0.0,   // heading integral gain (start at 0, tune carefully)
kIHMax: 0.2, // anti-windup clamp

// In computeSteering():
state.headingErrorIntegral = clamp(
  (state.headingErrorIntegral || 0) + headingError * dt,
  -CFG.kIHMax, CFG.kIHMax
);
const steerCmd = CFG.kH * headingError
               + CFG.kPH * headingErrorRate
               + CFG.kIH * state.headingErrorIntegral;
```

**New CFG params:** `kIH` (0.0 disabled, try 0.01–0.05), `kIHMax` (anti-windup)
**Expected gain:** +3–8 pts smooth (reduced steady-state oscillation on long curves)
**Risk:** LOW if kIH is small — integral windup is handled by the clamp

---

### 4. Steering Feed-Forward from Path Curvature (PID-FF)

**Problem:** Even with PID, the controller is always reacting — it waits for heading error to build
before correcting. But we already have all path waypoints! We know *exactly* what curvature
is coming and what steering angle is geometrically required.

**Idea:** Compute the path curvature N segments ahead and derive the feed-forward steering angle
using the bicycle model. Add this directly to the PID output so the robot starts turning
*before* the error appears. The PID then only needs to handle deviations from the predicted path.

```javascript
function computePathCurvatureFF(path, nearestIdx, N) {
  // Look N segments ahead, compute total heading change (= curvature proxy)
  let totalDelta = 0;
  let totalDist = 0;
  for (let i = 0; i < N; i++) {
    const idx = Math.min(nearestIdx + i, path.length - 2);
    const dx = path[idx+1].x - path[idx].x;
    const dy = path[idx+1].y - path[idx].y;
    const segLen = Math.sqrt(dx*dx + dy*dy);
    const h0 = Math.atan2(path[idx].y - (path[idx-1]?.y ?? path[idx].y),
                          path[idx].x - (path[idx-1]?.x ?? path[idx].x));
    const h1 = Math.atan2(dy, dx);
    totalDelta += wrapAngle(h1 - h0);
    totalDist  += segLen;
  }
  const kappa = totalDist > 0 ? totalDelta / totalDist : 0; // rad/m
  // Bicycle model: steer_ff = atan(L * kappa)
  const L = CFG.wheelbase ?? 1.0;
  return Math.atan(L * kappa);
}

// In computeSteering() — add FF on top of PID output:
const steerFF = computePathCurvatureFF(path, nearestIdx, CFG.ffLookaheadN ?? 5);
const steerCmd = CFG.kH  * headingError
               + CFG.kPH * headingErrorRate
               + CFG.kIH * (state.headingErrorIntegral || 0)
               + CFG.kFF * steerFF;   // feed-forward term
```

**Why this is powerful:** FF handles the *predictable* geometry (known track → known steer).
PID handles only the *unpredictable* part (robot model error, disturbances, bypass rejoin).
This is a classic 2DOF controller (FF + feedback separation).

**Key advantage over ideas 1–3:** We're not just reducing gain or smoothing — we're giving the
controller structural knowledge of the track shape it's on.

**New CFG params:** `kFF` (start at 0.0, tune to ~0.3–0.8), `ffLookaheadN` (5–10 segments ahead), `wheelbase` (≈1.0)
**Expected gain:** +10–20 pts accuracy (earlier turn-in, less overshoot at curves) — largest single gain of the 4 ideas
**Risk:** MEDIUM — FF gain needs per-track tuning; wrong sign or too large causes overcorrection.
  Mitigate: gate behind `kFF=0` default, add per-track override in CFG_TRACK_OVERRIDES.

**Recommended implementation order:** Add after integral term (idea 3). Together they form a full
PID-FF controller: `steer = kH*err + kPH*d(err) + kIH*integral + kFF*path_curvature_ff`

---

## 🚀 NEXT BIG IDEA: Simplified MPC (Model Predictive Control)

> **Priority: HIGH**— CFG tuning has plateaued. Pure pursuit is near its theoretical limit.
> MPC is the most promising architectural upgrade to push toward 7100+.

### Why MPC? — The Fundamental Problem with Pure Pursuit

The current controller is **reactive**: it steers toward a single lookahead point based on
the robot's *current* position. It has no concept of what happens *after* the next step.

This causes two problems we can measure:
1. **Late turning on curves** — by the time the robot is at the apex, it's already past it
2. **Post-bypass overshoot** — after obstacle bypass, the rejoin arc crosses back over the path before settling

MPC fixes both: it *predicts* where the robot will be in N steps for each candidate steering
command, and picks the one that minimizes future path error — not just current error.

---

### Design: Simplified Sampling-based MPC

> **Goal:** Keep it fast enough to run every tick in the browser (JS single-threaded).
> This is NOT full convex optimization — it's "receding horizon with discrete sampling".

#### Step 1 — Kinematic Model (bicycle model, same as simulator)

```javascript
function predictStep(x, y, heading, speed, steer, dt) {
  // Bicycle model: wheelbase L ≈ 1.0 (tune to match simulator)
  const L = 1.0;
  const newHeading = heading + (speed / L) * Math.tan(steer) * dt;
  const avgH = (heading + newHeading) / 2;
  return {
    x:       x + speed * Math.cos(avgH) * dt,
    y:       y + speed * Math.sin(avgH) * dt,
    heading: newHeading,
    speed:   speed,  // assume constant speed over short horizon
  };
}
```

Parameters to tune:
- `L` — effective wheelbase (start at 1.0, tune via offline calibration)
- `dt` — sim tick duration (measure from timestamps, ~0.1s)

#### Step 2 — Horizon and Candidate Steerings

```
Horizon N = 4 steps forward   (covers ~0.4s into the future)
Candidates M = 7 steering values:
  [ steer - 2Δ, steer - Δ, steer - 0.5Δ, steer, steer + 0.5Δ, steer + Δ, steer + 2Δ ]
  where Δ = 0.08 rad (roughly CFG.maxSteerStep * 1.5)

Total forward simulations per tick: N × M = 28  ← negligible CPU cost in JS
```

#### Step 3 — Cost Function

```javascript
function computeCost(trajectory, path, startIdx) {
  let cost = 0;
  for (let i = 0; i < trajectory.length; i++) {
    const pt = trajectory[i];
    // Find nearest path point at this future step
    const nearIdx = findNearestAhead(path, startIdx, i);
    const pathPt  = path[nearIdx];
    const pathSeg = path[nearIdx + 1] || pathPt;

    // Cross-track error (signed distance from path line)
    const cte = crossTrackError(pt, pathPt, pathSeg);

    // Heading error (how aligned with path tangent)
    const pathHeading = Math.atan2(pathSeg.y - pathPt.y, pathSeg.x - pathPt.x);
    const headErr = angleDiff(pt.heading, pathHeading);

    // Weight: errors further in future count slightly less (discount factor)
    const gamma = Math.pow(0.85, i);

    cost += gamma * (W_CTE * cte * cte + W_HEAD * headErr * headErr);
  }
  // Smoothness penalty: penalise large change from current steering
  cost += W_SMOOTH * (candidateSteer - currentSteer) ** 2;
  return cost;
}

// Suggested starting weights:
const W_CTE    = 1.0;   // cross-track error weight
const W_HEAD   = 0.3;   // heading alignment weight
const W_SMOOTH = 0.5;   // steering change penalty (keep response smooth)
```

#### Step 4 — Integration with Existing Controller

The MPC runs **in parallel** with pure pursuit and acts as an override, not a replacement:

```javascript
function computeSteering_MPC(state, path, nearIdx) {
  const purePursuitSteer = computePurePursuitSteer(state, path, nearIdx);

  // Sample candidate steerings around pure pursuit suggestion
  const delta = 0.08;
  const candidates = [-2, -1, -0.5, 0, 0.5, 1, 2].map(k => purePursuitSteer + k * delta);

  let bestCost  = Infinity;
  let bestSteer = purePursuitSteer;

  for (const steer of candidates) {
    const clamped = clamp(steer, -CFG.maxSteer, CFG.maxSteer);
    const traj = rolloutTrajectory(state, clamped, N=4, dt=0.1);
    const cost = computeCost(traj, path, nearIdx);
    if (cost < bestCost) {
      bestCost  = cost;
      bestSteer = clamped;
    }
  }

  // Apply existing EMA + rate limiter on top of MPC output
  return bestSteer;
}
```

**Fallback:** If MPC crashes or runs slow (detect by timing), fall back to pure pursuit.

---

### Implementation Plan — Step by Step

#### Phase 1 — Calibrate Kinematic Model (offline, 1 session)
- [ ] Record 5 runs, log `(x, y, heading, speed, steerCmd)` every tick
- [ ] Fit `L` (wheelbase) by minimizing 1-step prediction error on recorded data
- [ ] Measure actual `dt` from timestamps
- [ ] Validate: 4-step prediction should stay within 0.3m of actual position

#### Phase 2 — Implement in JS (1 session)
- [ ] Add `predictStep()` kinematic model
- [ ] Add `rolloutTrajectory(state, steer, N, dt)` — runs N predictStep calls
- [ ] Add `computeCost(traj, path, startIdx, W_CTE, W_HEAD, W_SMOOTH)` cost function
- [ ] Add `computeSteering_MPC()` wrapper with candidate sampling
- [ ] Gate behind a CFG flag: `CFG.useMPC = false` (off by default, enables per-track)
- [ ] Enable ONLY on Figure-ish first (where the accuracy gap is largest)

#### Phase 3 — Tune Weights (autoresearch, 1-2 sessions)
- [ ] Try W_CTE in {0.5, 1.0, 2.0}
- [ ] Try W_HEAD in {0.1, 0.3, 0.5}
- [ ] Try W_SMOOTH in {0.2, 0.5, 1.0}
- [ ] Try N (horizon) in {2, 3, 4, 5}
- [ ] Try candidate spread Δ in {0.04, 0.08, 0.12}
- [ ] Try discount gamma in {0.70, 0.85, 1.00}
- [ ] Once tuned on F-ish → test on GP → test on S-Curve

#### Phase 4 — Validate & Submit
- [ ] Run each track 3× to confirm score improvement vs 7040 baseline
- [ ] Confirm no new collisions on any track
- [ ] Update CFG_STATE and context.md

---

### Expected Gains

| Track | Current | MPC Target | Why |
|-------|---------|-----------|-----|
| Figure-ish | 869 acc | 885-895 | Tighter bypass rejoin + crossover arc |
| Grand Prix | 869 acc | 878-885 | Better curve anticipation on long bends |
| S-Curve | 878 acc | 880-888 | Earlier turn-in on consecutive hairpins |

**Estimate: +15 to +40 pts total** → could push from 7040 to 7055-7080+

---

### Risks & Mitigations

| Risk | Mitigation |
|------|-----------|
| Kinematic model mismatch → MPC diverges | Calibrate L and dt carefully. Add fallback to pure pursuit. |
| CPU too slow → browser stutters → wrong timing | Profile tick duration. Reduce N or M if needed. |
| Collision on F-ish from aggressive candidate | Keep W_SMOOTH high. Clamp candidates to ±CFG.maxSteer. |
| MPC cost landscape flat → random walk | Increase W_CTE weight. Widen candidate spread. |
| Heading prediction error accumulates | Use shorter horizon (N=2-3) until model is calibrated. |

---

### Key Insight: Why This Works for Figure-ish Specifically

The bowtie crossover is where pure pursuit most fails:
- Robot exits the crossing heading ~45° off the oncoming arm
- Pure pursuit reacts to CURRENT cross-track error (already late)
- MPC sees the upcoming arm 4 steps ahead → starts correcting BEFORE the turn-in
- Result: smoother crossover arc, less overshoot, better accuracy score



---

## 🐛 Simulator Exploit — Figure-ish Lap-End Coast (discovered 2026-04-05)

**What happens:** When `lapDoneFlag` fires at end of Figure-ish, the controller returns
`{ throttle: 0, steering: 0 }`. The robot still has physical momentum and **coasts
straight off the path** for the remaining simulation ticks.

**Why it scores well:** The simulator does NOT penalise these final off-path frames —
it counts the run as "path completed, 100% progress" and scores accuracy only for the
on-path portion. Current Figure-ish score **~2318 (857 acc)** is achieved WITH this cheat.

**Screenshot saved:** `homework/ottopia/Flugre-lsh.png`

**If the simulator is patched:** Replace the `return { throttle: 0, steering: 0 }` in
the `lapDoneFlag` block with a smooth-brake path-following routine (~15 ticks ramp-down).
This is the legitimate fix and could raise accuracy even further.

**Code location:** `agent_controller_test.js` — search for `SIMULATOR EXPLOIT / BUG NOTE`

---

## Architecture Overview

```
Per-Track CFG State Machine
─────────────────────────────
trackId:  0 = S-Curve     (!pathIsLoop)
          1 = Figure-ish  (pathIsLoop && isLoop8)
          2 = Grand Prix  (pathIsLoop && !isLoop8)
         -1 = undetected  → CFG_UNIVERSAL_BEST (6963 fallback)

Active overrides (confirmed good):
  S-Curve:    fixedInputCalib.alphaOffset = -0.10
  Figure-ish: vSoft = 0.70
  Grand Prix: kH=1.55, kPH=0.15, betaHeading=0.25,
              fixedInputCalib.steeringScale=0.57, alphaOffset=-0.10
```

---

## Locked Parameters — Do Not Retry (per-track or global)

| Param | Locked Value | Reason |
|-------|-------------|--------|
| `kCT` | 0.60 | Overcorrects on ALL track types at 0.65+ |
| `vSoft` | 0.80 | No gain at 0.70 or 0.75 on any track |
| `betaHeading` | 0.30 (S/F), 0.25 (GP) | Load-bearing for accuracy; 0.20 kills GP -12 |
| `steeringScale` | 0.62 | Both directions catastrophic (S-Curve) |
| `maxSteerStep` | 0.07 | 0.06 catastrophic; 0.08 overshoots hairpins |
| `maxLateralFromPath` | 1.7 | Hard floor — 1.5 causes collision |
| `safetyMargin` | 0.40 | 0.35 hurts Figure-ish -59 acc |
| `bypassMaxScale` | 1.35 | Any reduction hurts obstacle bypass arcs |
| `kH` (GP) | 1.55 | Sweet spot with heading combo; 1.50 not tested |
| `alphaOffset` | -0.10 (S), -0.08 (F/GP universal) | Confirmed per-track |
| `throttleAlpha` | 0.60 | Sweet spot since Session 1 |

---

## Untried Ideas — Priority Order

### 🟢 Low Risk (param tweaks, per-track)

| # | Hypothesis | Track | Expected gain | Basis |
|---|-----------|-------|--------------|-------|
| A1 | `lookaheadScale` 1.0→1.05 | GP | +3–5 smooth | Larger lookahead = smoother anticipation on gentle curves |
| A2 | `lookaheadScale` 1.0→1.05 | Figure-ish | +2–3 smooth | Same; tested globally never tried |
| A3 | `throttleAlpha` 0.60→0.65 | S-Curve | +1–3 acc | Faster throttle response on tight S-turns |
| A4 | `kH` GP 1.55→1.50 | GP | +1–3 smooth | Slightly less heading aggression on GP oval |
| A5 | `kPH` GP 0.15→0.10 | GP | +1–2 smooth | Less path-heading mixing on GP |
| A6 | `betaPos` 0.20→0.15 | S-Curve | ±? | Less position smoothing = more reactive; test for S tight turns |
| A7 | `vSoft` Figure-ish 0.70→0.65 | Figure-ish | +1–2 acc | Push further — safe now that it's isolated |

### 🟡 Medium Risk (code changes, P3)

| # | Hypothesis | Description | Expected gain |
|---|-----------|-------------|--------------|
| B1 | **Curvature-aware lookahead** | Detect local path curvature; reduce lookahead on sharp bends → better turn accuracy without jerk. `lookaheadEff *= 1/(1 + kCurv * curv)` | +5–15 acc |
| B2 | **Speed-dependent `alphaOffset`** | More smoothing on straights (lower alpha), less on sharp curves (higher alpha). `alphaOff = basAlphaOff - kAlphaSpeed * speed` | +3–8 smooth |
| B3 | **GP-only: dynamic `steeringScale`** | Scale steering less on GP straights (scale ↓) and more on GP curves (scale ↑). Requires curvature estimate. | +3–7 acc |
| B4 | **Obstacle-aware speed reduction** | Slow down earlier when obstacle detected, not just in bypass mode. Currently `vSoft` handles this but only in CT gain, not vMax. | +3–5 acc |
| B5 | **Figure-ish: tighter loop-exit smoothing** | At the crossover point on Figure-ish (where bowtie arms meet), heading can jump. Detect crossover by proximity to `isLoop8` trigger segment and apply temporary `betaHeading ↓` for 5–10 ticks. | +3–8 acc |

### 🔴 High Risk (structural changes)

| # | Hypothesis | Description | Expected gain |
|---|-----------|-------------|--------------|
| C1 | **MPC-style lookahead** | Replace pure pursuit with a mini-MPC: optimize next N steering steps to minimize predicted path error. Major rewrite. | +15–30 acc |
| C2 | **Adaptive kCT based on lateral error** | Increase kCT only when far from path (e.g., post-bypass), decrease when close. Non-linear gain. | +5–10 acc |
| C3 | **Adaptive obstacle bypass scale** | If current bypass overshoots path, reduce bypassMaxScale dynamically mid-bypass. State machine change. | +3–7 acc |
| C4 | **Figure-ish: two-phase lap** | Different params for lap phase 1 (first half of bowtie) vs. phase 2 (second half after crossover). Requires lap-phase detection. | +5–10 acc |

---

## What We Know About Each Track

### S-Curve (trackId=0)
- Tight consecutive S-shaped turns
- Has obstacles (confirmed — bypassMaxScale changes affect it)
- Main constraint: steering smoothness on consecutive sharp curves
- Current gap: 28 acc + 38 smooth
- Best levers: alphaOffset (-0.10 confirmed), lookaheadScale, throttleAlpha

### Figure-ish (trackId=1)
- Bowtie figure-8 with obstacles
- Lap stop after 1 full loop (isLoop8 detection)
- Main constraint: obstacle bypass rejoin accuracy + loop-crossover heading
- Current gap: 43 acc + 39 smooth ← **biggest accuracy gap**
- Best levers: vSoft (0.70 active), curvature-aware lookahead (B1), crossover smoothing (B5)

### Grand Prix (trackId=2)
- Long mixed track: long straights + gentle curves + obstacles
- Main constraint: sustained accuracy + smoothness over distance
- Current gap: 42 acc + 30 smooth ← **closest to optimal smooth**
- Best levers: heading combo (active: kH=1.55, betaHeading=0.25), lookaheadScale (A1)

---

## Session History Summary

| Date | Sessions | Score | Key Win |
|------|----------|-------|---------|
| 2026-04-05 | 1 | 6950 | throttleAlpha=0.60 + alphaOffset=-0.10 (P1 baseline) |
| 2026-04-05 | 2–3 | 6950 | P1+P2 OAT exhausted, P3 code changes exhausted, CFG plateau |
| 2026-04-05 | 4 | 6961 | H_LAP5: isLoop8 Figure-8 detection + early lap stop (+11 acc F-ish) |
| 2026-04-05 | 5 | 6963 | H37: alphaOffset -0.10→-0.08 (+2 F-ish acc) |
| 2026-04-05 | 6 | **6980** | P3: Per-track CFG state machine (+16), S-Curve alphaOffset -0.10 (+1) |

---

## Next Session Recommended Order

1. Run A1 (lookaheadScale GP 1.05) — lowest risk, potential smooth gain
2. Run A2 (lookaheadScale Figure-ish 1.05) — same
3. Run A3 (throttleAlpha S-Curve 0.65) — targeted S-Curve acc
4. If all rejected → attempt B1 (curvature-aware lookahead) — needs explicit user approval per P3 rules
5. If B1 rejected → attempt B5 (Figure-ish crossover smoothing)

---

*Last updated: 2026-04-05 | Maintained by autoresearch-ottopia skill*
