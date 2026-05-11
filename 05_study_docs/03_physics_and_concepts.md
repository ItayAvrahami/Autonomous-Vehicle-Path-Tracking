# 03 — Physics, Theory, and Concepts

> **Purpose:** Precise record of every principle, equation, and physical intuition that underlies
> the system. Fill each section completely — every variable must be defined, every model must have
> its validity region stated, every concept must be explainable in 30 seconds without notes.

---

## Master Equation Reference Table

| ID | Equation | What it computes | Domain | Units |
|----|----------|-----------------|--------|-------|
| EQ-01 | `lookaheadEff = lookaheadMin + kLookSpeed * speed` | Speed-adaptive lookahead distance | Reference generator | meters |
| EQ-02 | `headingErr = atan2(ty-py, tx-px) - heading_filtered` | Heading error to lookahead point | Steering law | radians |
| EQ-03 | `steer_cmd = kH*headingErr + kPH*d(headingErr)/dt + kCT*crossTrackErr` | Raw steering command | Steering law | normalized [-1,1] |
| EQ-04 | `alphaEff = clamp(alphaUI + alphaOffset, 0, 1)` | Effective EMA coefficient for steering | Signal chain | dimensionless |
| EQ-05 | `steerSmooth = (1-alphaEff)*prev + alphaEff*steer_cmd` | EMA-smoothed steering | Signal chain | normalized |
| EQ-06 | `dSteer = clamp(steerSmooth - prev, -maxSteerStep, +maxSteerStep)` | Rate-limited steering delta | Signal chain | normalized/tick |
| EQ-07 | `throttleSmooth = (1-throttleAlpha)*prevThrottle + throttleAlpha*throttleRaw` | Smoothed throttle | Speed control | normalized |
| EQ-08 | `isLoop8 = any(dist(segment, path[0]) < 2.5m) for non-terminal segments` | Figure-ish bowtie classifier | Track detection | boolean |

---

## Variable Glossary

| Symbol | Meaning | Units | Typical range | Source |
|--------|---------|-------|--------------|--------|
| `x, y` | Robot position in world frame | meters | track-dependent | Noisy pose input |
| `heading` | Robot heading angle from +x axis, CCW positive | radians | [-π, π] | Noisy pose input |
| `speed` | Robot forward speed | m/s | [0, 6] | Noisy pose input |
| `heading_filtered` | EMA-smoothed heading | radians | [-π, π] | Computed (betaHeading EMA) |
| `tx, ty` | Lookahead target point | meters | path extent | Computed (pure pursuit) |
| `headingErr` | Angle from robot to lookahead target minus current heading | radians | [-π, π] | Computed |
| `crossTrackErr` | Signed lateral distance from nearest path point | meters | [-2, +2] | Computed |
| `steer_cmd` | Raw PD steering output before smoothing | normalized | [-1, 1] | Computed |
| `steerSmooth` | EMA output (pre-rate-limiter) | normalized | [-1, 1] | Computed |
| `finalSteer` | Rate-limited steering output to actuator | normalized | [-1, 1] | Output |
| `throttleRaw` | Unsmooothed throttle command | normalized | [-1, 1] | Computed |
| `throttleSmooth` | EMA-smoothed throttle output | normalized | [-1, 1] | Output |
| `lookaheadEff` | Effective lookahead distance (speed-adaptive) | meters | [1.2, 4.5] | Computed |
| `alphaEff` | Effective EMA coefficient for steering | dimensionless | [0.20, 0.35] | Computed |
| `prevSteering` | Previous tick's final steering output (EMA state) | normalized | [-1, 1] | State |
| `nearestIdx` | Index of closest path waypoint to robot | integer | [0, len-1] | Computed |
| `kH` | Proportional heading gain | dimensionless | [1.25, 1.60] | Parameter |
| `kPH` | Derivative heading gain | dimensionless | [0.03, 0.15] | Parameter |
| `kCT` | Cross-track error gain | dimensionless | [0.50] F-ish | Parameter |
| `alphaOffset` | Shift applied to default alphaUI (0.35) | dimensionless | [-0.10] | Parameter |
| `maxSteerStep` | Maximum steering change per tick (rate limiter cap) | normalized/tick | [0.06, 0.07] | Parameter |
| `throttleAlpha` | EMA coefficient for throttle | dimensionless | [0.60, 0.75] | Parameter |
| `betaHeading` | EMA coefficient for heading input filter | dimensionless | [0.25, 0.30] | Parameter |
| `betaPos` | EMA coefficient for position input filter | dimensionless | [0.20] | Parameter |
| `betaSpeed` | EMA coefficient for speed input filter | dimensionless | [0.10] F-ish only | Parameter |
| `lookaheadMin` | Minimum lookahead at zero speed | meters | [1.2] | Parameter |
| `kLookSpeed` | Lookahead growth rate with speed | m/(m/s) | [0.20] | Parameter |
| `vMaxCap` | Per-track maximum speed cap | m/s | [5.0, 6.0] | Parameter |
| `kTurnSlow` | Steering-magnitude-based speed reduction factor | dimensionless | [0.55, 0.60] | Parameter |
| `bypassMinScale` | Minimum obstacle bypass arc scale | dimensionless | [0.65] F-ish floor | Parameter |
| `detourPathBlend` | Blend factor between bypass arc and direct path | dimensionless | [0.15] | Parameter |
| `maxLateralFromPath` | Maximum allowed lateral deviation during detour | meters | [1.7] | Parameter |
| `safetyMargin` | Added clearance around obstacle radius | meters | [0.40] | Parameter |

---

## Coordinate System and Sign Conventions

**Reference frame:** World frame. x = East (right), y = North (up). This is the simulator's native frame.

**Sign conventions:**

| Quantity | Positive direction | Negative direction |
|---------|-------------------|-------------------|
| heading | CCW from +x axis (left turns increase heading) | CW (right turns decrease heading) |
| steering | Left turn (positive heading change) | Right turn |
| cross-track error | Left of path direction | Right of path direction |
| throttle | Forward (acceleration) | Reverse (braking) |

**Angle wrapping:** Heading error is wrapped to [-π, π] after computing atan2. No cumulative unwrapping.

**Units throughout:** All distances in meters. All angles in radians. All speeds in m/s. Steering and throttle are normalized to [-1, 1].

---

## Core Concept 1: Pure Pursuit Reference Generation

### 1.1 Plain-Language Explanation

Pure pursuit computes a target point on the path at a fixed arc-length ahead of the robot, then steers toward that point. The distance to the target (lookahead distance) controls how aggressively the robot tracks curves. A larger lookahead produces smoother but less accurate tracking; a smaller lookahead produces tighter but more oscillatory tracking.

In this system, the lookahead distance grows linearly with speed so the robot always has enough visual horizon to react before reaching a curve.

---

### 1.2 Governing Equations

**EQ-01 — Speed-adaptive lookahead:**
```
lookaheadEff = lookaheadMin + kLookSpeed * speed
             = 1.2 + 0.20 * speed

At speed = 0:   lookaheadEff = 1.2 m
At speed = 6:   lookaheadEff = 2.7 m   (lookaheadMax = 4.5 is NEVER reached)
```

**EQ-02 — Heading error to lookahead target:**
```
headingErr = atan2(ty - py, tx - px) - heading_filtered
```

| Symbol | Meaning | Units |
|--------|---------|-------|
| `ty, tx` | Lookahead target point | meters |
| `py, px` | Robot filtered position | meters |
| `heading_filtered` | EMA-smoothed robot heading | radians |
| `headingErr` | Angle from current heading to target direction | radians |

**What this equation says:** The target direction is the angle from the robot to the lookahead point. Subtracting the current heading gives how much the robot needs to turn. Positive = turn left.

**Equation intuition:** At zero cross-track error, headingErr is zero when the robot is already pointing at the target. At a tight curve, the target point is displaced to the side — headingErr becomes large — and the steering corrects.

---

### 1.3 Derivation / Origin

The lookahead point is found by traversing cumulative arc length along the path from `nearestIdx` until the arc length equals `lookaheadEff`. The heading error formula follows directly from the atan2 geometry — no approximation. The linear lookahead-speed relationship is empirical (tuned), not derived from dynamics.

---

### 1.4 Assumptions

| Assumption | What breaks if violated | Evidence it holds |
|-----------|------------------------|-------------------|
| Path waypoints are ordered along the direction of travel | Nearest-index window search misses the true nearest point | Confirmed for all 3 tracks by inspection |
| Robot speed is bounded (0–6 m/s) | Lookahead grows without bound | Simulator enforces vMax |
| Path is dense enough that arc-length interpolation is accurate | Target point jumps | All 3 track paths have sufficient waypoint density |

---

### 1.5 When the Model Is Valid

- Speed < 6 m/s (lookaheadEff stays within tested range)
- Path curvature radius > ~1.5 m (smaller radii require extremely short lookahead that violates smooth arc geometry)
- Robot is within ~2 m of the path (window search still finds correct nearest index)

---

### 1.6 When the Model Breaks

| Failure condition | Effect | Mitigation |
|-----------------|--------|-----------|
| Robot far off path (>2 m) after obstacle bypass | nearestIdx window misses true nearest → controller steers to wrong segment | forwardWindow=15 provides sufficient buffer; tested in all 3 tracks |
| Lookahead distance shorter than curve radius | Target point also on the curve → heading error oscillates (confirmed: kCurv=2.0 → -141 pts) | Do not reduce lookaheadMin below 1.2 m; kLookSpeed locked at 0.20 |
| Path end reached on non-loop track | No forward waypoints → lookahead clips to last waypoint | Terminal stop logic activates before path end |

---

### 1.7 Intuitive Example

A driver looking 30 meters ahead on a winding road will steer gently and smoothly. The same driver looking only 5 meters ahead will over-correct every small bend, causing oscillation. The lookahead distance is the driver's visual horizon. For this system at max speed (6 m/s), the effective horizon is 2.7 m — a conservative value that prioritizes smoothness over tight curve tracking.

---

### 1.8 Common Misconceptions

| ❌ Wrong belief | ✅ Correct understanding | Why it is tempting |
|----------------|------------------------|-------------------|
| Shorter lookahead on curves gives tighter tracking | Shorter lookahead on curves causes oscillation (-141 pts confirmed) | "Shorter lookahead = looking closer = more accurate" seems correct intuitively |
| lookaheadMax is the binding constraint | lookaheadEff at max speed = 2.7 m; lookaheadMax = 4.5 m is never reached | lookaheadMax appears prominently in the config |
| lookaheadMin is a critical tuning parameter | 1.5→1.2 produced zero difference — kLookSpeed is the real lever | lookaheadMin is tunable and tempting to adjust |

---

### 1.9 30-Second Interview Explanation

"Pure pursuit picks a target point on the path at a fixed distance ahead — the lookahead distance.
The controller then steers to point directly at that target. In this system, the lookahead distance
grows with speed so the robot looks further ahead when going fast. The key counter-intuitive result:
shorter lookahead on tight curves causes oscillation, not tighter tracking — because the target point
is also on the curve and the heading error oscillates. We confirmed this experimentally: reducing
lookahead on curves cost -141 pts."

---

---

## Core Concept 2: Exponential Moving Average (EMA) Filtering

### 2.1 Plain-Language Explanation

EMA is a first-order IIR filter that computes a weighted average of the current input and all previous inputs, with exponentially decaying weights for older values. It is controlled by a single coefficient alpha: alpha=1 means no filtering (raw signal), alpha→0 means the output barely responds (maximum lag). In this system, EMA is applied to pose inputs (heading, position, speed) to reduce noise, and to the steering and throttle outputs to reduce jerk.

---

### 2.2 Governing Equations

**EQ-04 — Effective EMA coefficient:**
```
alphaEff = clamp(alphaUI + alphaOffset, 0, 1)
         = clamp(0.35 + (-0.10), 0, 1)
         = 0.25
```

**EQ-05 — EMA update (steering output):**
```
steerSmooth = (1 - alphaEff) * prevSteering + alphaEff * steer_cmd
            = 0.75 * prevSteering + 0.25 * steer_cmd
```

| Symbol | Meaning | Units |
|--------|---------|-------|
| `alphaUI` | Base EMA coefficient (simulator API default) | dimensionless, = 0.35 |
| `alphaOffset` | Per-track adjustment to alphaUI | dimensionless, tuned = -0.10 |
| `alphaEff` | Effective EMA coefficient after offset | dimensionless, = 0.25 |
| `prevSteering` | Previous tick's final output (EMA memory) | normalized |
| `steer_cmd` | Current tick's raw steering command | normalized |
| `steerSmooth` | Filtered steering (input to rate limiter) | normalized |

**What this equation says:** Each tick, the output moves 25% of the way from the previous output toward the new command. At alpha=0.25, the time constant is approximately 1/0.25 = 4 ticks.

**Equation intuition:** At alpha=1: output = input (no filtering). At alpha=0: output = previous output (frozen). At alpha=0.25: the output responds but with ~4-tick lag. The optimal value is the alpha that rejects pose noise without introducing enough lag to delay corrections on fast maneuvers.

---

### 2.3 Assumptions

| Assumption | What breaks if violated | Evidence it holds |
|-----------|------------------------|-------------------|
| Noise is zero-mean and stationary | EMA cannot distinguish trend from noise | Observed in practice — no systematic drift |
| The optimal alpha is fixed (not speed-dependent) | Fixed alpha is suboptimal in different speed regimes | Speed-dependent alpha attempted (+/- 0.02) → -22 pts; fixed 0.25 is already optimal |

---

### 2.4 When the Model Breaks

| Failure | Trigger | Effect | Observed |
|---------|---------|--------|---------|
| Too much lag (alpha too low) | betaHeading=0.22 (heading input EMA) | acc -136 pts — controller responds to past state | Yes — confirmed experiment |
| Too little filtering (alpha too high) | alpha→1 | Raw noisy pose drives steering → jitter | Not directly tested, but theory |
| Two EMAs in series, wrong order | Output EMA placed AFTER rate limiter | Collision on Grand Prix | Yes — H17 collision |

---

### 2.5 Intuitive Example

A thermometer that shows today's temperature as 90% of yesterday's reading plus 10% of today's actual temperature. It responds slowly to rapid changes (high alpha = unresponsive = very delayed) but is very smooth. A thermometer that shows 100% of today's reading is completely responsive but noisy. For this system, alpha=0.25 means: "give 25% weight to the new command, 75% weight to what we were doing." This is the experimentally confirmed sweet spot.

---

### 2.6 Common Misconceptions

| ❌ Wrong belief | ✅ Correct understanding | Why tempting |
|----------------|------------------------|-------------|
| Lower alpha = smoother = always better | Too low → too much lag → accuracy crash at betaHeading=0.22 | "More smoothing" sounds safe |
| EMA order (before/after rate limiter) doesn't matter | Order is load-bearing: EMA must come FIRST | Both are smoothing operations — why would order matter? Because rate limiter caps the already-smoothed signal, not the raw spike |
| EMA on inputs and EMA on outputs serve the same purpose | Input EMA: removes sensor noise. Output EMA: reduces actuator jerk. Both reduce bandwidth — compounding them reduces it further | Both are called "EMA" |

---

---

## Core Concept 3: PD Steering Law

### 3.1 Plain-Language Explanation

The PD steering law converts the geometric error between the robot and its target into a steering command. The P (proportional) term steers in proportion to how far off course the robot is. The D (derivative) term damps the correction when the robot is already turning in the right direction, preventing overshoot and oscillation.

---

### 3.2 Governing Equation

**EQ-03:**
```
steer_cmd = kH * headingErr + kPH * d(headingErr)/dt + kCT * crossTrackErr
```

| Symbol | Meaning | Units | Final value |
|--------|---------|-------|-------------|
| `kH` | Proportional heading gain | 1/rad (normalized) | 1.60 S / 1.25 F-ish / 1.45 GP |
| `kPH` | Derivative heading gain | 1/(rad/tick) | 0.15 S / 0.03 F-ish / 0.05 GP |
| `kCT` | Cross-track error gain | 1/m (normalized) | 0 global / 0.50 F-ish |
| `headingErr` | Current heading error | radians | from EQ-02 |
| `d(headingErr)/dt` | Change in heading error per tick | rad/tick | computed from consecutive ticks |
| `crossTrackErr` | Signed lateral distance from path | meters | from nearest path point |

**P term:** proportional correction — steers the robot toward the target. Larger kH → faster correction but more oscillation risk.

**D term:** derivative damping — reduces the correction when heading error is already decreasing. Prevents the robot from overshooting the target heading. Critical on tight curves where heading error changes rapidly.

**CT term:** cross-track correction — provides a restoring force toward the path centerline, independent of heading error. Only active on Figure-ish (kCT=0.50); zero elsewhere (test showed no gain on S-Curve or GP).

---

### 3.3 Assumptions

| Assumption | What breaks if violated |
|-----------|------------------------|
| d(headingErr)/dt is a useful signal (not pure noise) | D term amplifies noise → chattering; mitigated by input EMA on heading |
| kH, kPH tradeoff is track-specific | Universal values compromise all three tracks |
| Cross-track error is well-defined (path is smooth) | CT correction pushes robot off path at path discontinuities |

---

### 3.4 Parameter Sensitivity

| Parameter | Increase effect | Decrease effect | Sweet spot |
|-----------|----------------|----------------|-----------|
| kH | Faster correction, oscillation risk, accuracy↑ then↓ | Sluggish tracking, accuracy↓ | Per-track (see above) |
| kPH | More damping, less overshoot | Less damping, possible overshoot | Downward trend: 0.15→0.03 on F-ish was +20 pts |
| kCT | Tighter path centering on F-ish | No correction when off-center | 0.50 on F-ish only |

---

### 3.5 Common Misconceptions

| ❌ Wrong belief | ✅ Correct understanding |
|----------------|------------------------|
| This is a PID controller | No integrator. P + D only. No windup risk, but also no steady-state error correction. |
| Higher kH always gives better accuracy | kH=1.85 caused oscillation → accuracy crash. Optimum is track-specific and narrow. |
| The D term should be dominant | D term stabilizes; P term drives. On these tracks, kPH << kH. The ratio kPH/kH ≈ 0.02–0.09. |

---

---

## Core Concept 4: Rate Limiting + Signal Chain Ordering

### 4.1 Plain-Language Explanation

A rate limiter caps the maximum change in steering per tick. It prevents abrupt steering jumps that would mechanically stress the actuator and cause score-penalized jitter. However, its position in the signal chain relative to the EMA filter is critical — the order determines whether the limiter caps pre-smoothed or post-smoothed signals.

---

### 4.2 Governing Equations

**EQ-05 + EQ-06 — Correct order (EMA FIRST, rate limiter SECOND):**
```
steerSmooth = (1 - alphaEff) * prevSteering + alphaEff * steer_cmd   ← EMA first
dSteer      = clamp(steerSmooth - prevSteering, -maxSteerStep, +maxSteerStep)  ← limiter second
finalSteer  = prevSteering + dSteer
```

| Symbol | Meaning | Final values |
|--------|---------|-------------|
| `maxSteerStep` | Max steering change per tick | 0.06 S-Curve, 0.07 Figure-ish / GP |
| `alphaEff` | EMA coefficient (see EQ-04) | 0.25 (S + GP), 0.35 (F-ish) |

**Why order matters:**
- EMA FIRST: The EMA reduces the magnitude of steer_cmd (toward prevSteering). The rate limiter then caps the residual small change. Limiter is rarely active because EMA has already smoothed.
- Limiter FIRST (wrong): The limiter caps the raw steer_cmd spike. The output is then passed through EMA, adding another lag. Fast maneuvers are double-lagged. Result: Grand Prix collision (H17 experiment).

---

### 4.3 Safety Floors

| Parameter | Hard floor | Consequence of crossing |
|-----------|-----------|------------------------|
| `maxSteerStep` | 0.06 (0.05 tested globally → -162 pts) | Rate limiter too restrictive → cannot track tight curves |
| `maxSteerStep` | 0.07 on F-ish/GP | Never reduce — causes collision in fast maneuvers |

---

### 4.4 Intuitive Example

Imagine a ship's rudder. An EMA on the helm command means: "ease the rudder toward the new heading, don't snap it." A rate limiter means: "never move the rudder more than X degrees per second." EMA first, then rate limiter: the rate limiter rarely fires because the EMA has already moderated the command. Rate limiter first, then EMA: the limiter clips spikes, then EMA smooths the clipped signal — double delay. The ship cannot turn fast enough in an emergency.

---

---

## Core Concept 5: Track Classification Algorithm

### 5.1 Plain-Language Explanation

The controller applies different parameters for each of the 3 tracks. To do this, it must identify which track is loaded from path geometry alone — no explicit track ID is provided by the API. The classifier uses two geometric heuristics: whether the path forms a loop (start ≈ end), and whether any mid-path segment crosses back near the start (the Figure-ish bowtie crossing).

---

### 5.2 Algorithm

**EQ-08:**
```
Step 1: pathIsLoop  = dist(path[0], path[-1]) < loopClosureThreshold
Step 2: isLoop8     = any(dist(path[i], path[0]) < 2.5 m) for i in [3, len-3]
Step 3: trackId classification:
        if !pathIsLoop:               trackId = 0  (S-Curve)
        if pathIsLoop && isLoop8:     trackId = 1  (Figure-ish)
        if pathIsLoop && !isLoop8:    trackId = 2  (Grand Prix)
        if undetected:                trackId = -1 (fallback to universal config)
```

**Why isLoop8 is needed:** Figure-ish and Grand Prix both have `pathIsLoop = true`. The bowtie
structure of Figure-ish causes the diagonal crossing segments to pass within 2.5 m of path[0].
Grand Prix is an oval — no mid-path segment comes close to path[0]. This is the discriminating feature.

---

### 5.3 Edge Cases

| Edge case | Problem | Solution |
|-----------|---------|---------|
| Figure-ish start ≈ end (closure false positive) | pathIsLoop=TRUE without isLoop8 would classify as Grand Prix | isLoop8 heuristic correctly classifies bowtie |
| Figure-ish center crossing at index ~5 | nearestIndex > len*0.5 guard triggers falsely at the bowtie crossing | Changed guard to nearestIndex >= len-3 |
| Unknown track (not one of the 3) | No override → CFG_UNIVERSAL_BEST (6963 fallback) | Graceful degradation — not optimal but safe |

---

---

## Core Concept 6: Obstacle Detour State Machine

### 6.1 Plain-Language Explanation

When an obstacle is detected in the robot's corridor ahead, the controller switches from tracking the path to tracking a detour arc around the obstacle. Once the obstacle is cleared, it rejoins the path. The state machine has three states: path-following, detour, and rejoin.

---

### 6.2 States and Transitions

```
path → (obstacle in corridor, dist < threshold) → detour
detour → (obstacle cleared AND robot past obstacle center) → rejoin
rejoin → (robot close to path AND moving toward path) → path
```

**Key parameters:**

| Parameter | Role | Hard floor | Notes |
|-----------|------|-----------|-------|
| `bypassMinScale` | Minimum arc radius scale | 0.65 on F-ish | 0.50 = COLLISION confirmed |
| `maxLateralFromPath` | Max allowed lateral deviation | 1.7 m | 1.5 m = COLLISION |
| `safetyMargin` | Added clearance around obstacle | 0.40 m | 0.35 m → -59 acc on F-ish |
| `detourPathBlend` | Blend between arc and direct bypass | 0.15 | 0.25+ = COLLISION or REJECT |
| `Ndetect` | Consecutive frames to confirm obstacle | 2 | 3 too slow, 1 too jittery |

---

### 6.3 Common Misconceptions

| ❌ Wrong belief | ✅ Correct understanding |
|----------------|------------------------|
| Tighter bypass = better accuracy | Any parameter tightening caused collision — obstacle geometry defines a physical minimum |
| detourPathBlend can be reduced for a tighter arc | 0.25/0.35/0.40 all rejected or collision in Overnight 2.0 — 0.15 is the floor |

---

## Sensitivity Analysis Summary

| Parameter | Increase 10%+ | Decrease 10%+ | Most sensitive metric | Best source |
|-----------|--------------|--------------|----------------------|-------------|
| kH | Oscillation → acc↓ | Sluggish → acc↓ | Accuracy | Overnight run P4-H10-12 |
| kPH | Over-damped → no effect | Under-damped, possible oscillation | Accuracy | FU-P (kPH trend) |
| alphaEff (alphaOffset) | More lag → acc↓ + smooth↓ | **Both improve** at 0.25; 0.20 crashes acc | Both | Session 1 |
| maxSteerStep | Limiter inactive, more jitter | -162 pts at 0.05 | Smoothness + Accuracy | H1, Session 1 |
| lookaheadScale F-ish | -85 acc at +0.05 | -55 acc at -0.05 | Accuracy | experiments |
| bypassMinScale F-ish | Wider bypass, marginal acc loss | COLLISION at 0.50 | Accuracy | Overnight 2.0 |
| throttleAlpha | Diminishing returns >0.75 | Slow speed response → acc↓ | Accuracy | Session 1 |
| kTurnSlow | Slower turns (over-slows) | Faster turns (may overshoot) | Accuracy | B1/B2 experiments |

---

## Equations Cheat Sheet

```
EQ-01  lookaheadEff = 1.2 + 0.20 * speed           →  target distance ahead (m)
EQ-02  headingErr   = atan2(ty-py, tx-px) - hdg     →  angle to steer (rad)
EQ-03  steer_cmd    = kH*hErr + kPH*dhErr + kCT*ctErr  →  raw steering [-1,1]
EQ-04  alphaEff     = clamp(0.35 - 0.10, 0, 1) = 0.25  →  EMA coefficient
EQ-05  steerSmooth  = 0.75*prev + 0.25*steer_cmd    →  pre-limiter steering
EQ-06  finalSteer   = prev + clamp(smooth-prev, -0.06, 0.06)  →  output [-1,1]
EQ-07  throttle     = (1-0.60)*prevThr + 0.60*raw   →  smoothed throttle [-1,1]
EQ-08  isLoop8      = any(dist(seg, path[0]) < 2.5) →  Figure-ish classifier
```

**Final parameter values (7060 score):**
```
S-Curve:    kH=1.60  kPH=0.15  alphaOffset=-0.10  maxSteerStep=0.06  vMaxCap=5.0   throttleAlpha=0.75
Figure-ish: kH=1.25  kPH=0.03  steeringScale=0.57  kCT=0.50          vMaxCap=6.0   bypassMinScale=0.65
Grand Prix: kH=1.45  kPH=0.05  alphaOffset=-0.10  steeringScale=0.50  lookaheadScale=0.95  vMaxCap=5.5
```

---

## Theory Gaps and Open Questions

| Gap | What is unknown | What would resolve it |
|-----|----------------|----------------------|
| Why kPH trend is downward across all 3 tracks (0.15→0.03) | Unknown mechanism — less D-term damping improves accuracy | Derive stability condition for PD on curved paths; check if kPH interacts with EMA lag |
| Why kH=1.25 on Figure-ish but 1.60 on S-Curve | Track curvature profile differences? | Measure average curvature per track; check if kH_optimal ∝ 1/curvature |
| Why betaSpeed=0 on S-Curve is better than any nonzero value | Speed filtering interacts with throttle law in S-Curve-specific way | Instrument throttleRaw vs throttleSmooth on S-Curve with betaSpeed=0 vs 0.10 |
| Score noise source (±5-10 pts) | Non-determinism in browser timing? Or genuine physics randomness? | Run same config 10× with fixed random seed; compare variance |

**Questions I cannot yet answer rigorously:**
1. What is the minimum stable lookahead distance as a function of path curvature radius for this pure pursuit implementation?
2. Why does kCT=0.50 help on Figure-ish but add nothing on S-Curve or Grand Prix?
3. What is the theoretical maximum achievable accuracy score given the observed score noise floor?
