# Ottopia Controller Implementation Plan

## 1. Goal
Implement and iterate a high-scoring hybrid controller with strict chunking:
1. P1: Reference generation
2. P2: Tracking and smooth control
3. P3: Obstacle detour/rejoin

Use behavior + score outcomes as primary debug signals.

## 2. Execution Order (Locked)
1. Build/fix P1 first
2. Then tune/validate P2
3. Then enable/tune P3
4. Revisit P1/P2 only for proven interaction bugs

## 3. Runtime Interface
- `computeLookaheadPoint(path, pose, lookaheadDist)`
- `computeControl(pose, targetPoint, params, obstacles)`

No API changes allowed.

## 4. Official Track Test Intent
### S-curve
- Use for baseline P1+P2 quality.
- Validate turn tracking, cross-track recovery, and steering smoothness.
- If score drops here first, prioritize lookahead/turn-control tuning.

### Figure-ish
- Use for branch-ambiguity and dense-geometry validation.
- Validate local projection stability and obstacle detour/rejoin precision.
- If score drops here first, prioritize P1 local search and detour width/rejoin behavior.

### Grand Prix
- Use for long-horizon robustness and sequential obstacle handling.
- Validate no cumulative drift and no state-machine degradation over time.
- If score drops here first, prioritize obstacle state reset and long-run stability.

## 5. Penalties and What Usually Causes Them
- Accuracy penalty: average cross-track error. Usually from wrong branch, corner cutting, or wide bypass.
- Smoothness penalty: steering jerk. Usually from aggressive gains, abrupt rejoin, or insufficient steering shaping.
- Progress penalty: path coverage loss. Usually from over-conservative speed or stuck behavior.
- Divergence penalty (`x0.4`): large path departure (>15 m).
- Collision penalty (`-600` each): late detection, narrow clearance, poor side lock, or premature rejoin.

## 6. P1 Implementation Checklist
1. Maintain persistent `nearestIndex`
2. Use local segment window search (`backWindow`, `forwardWindow`)
3. Project filtered pose to best segment
4. Advance forward by effective lookahead:
   - `lookaheadEff = clamp(base + kLookSpeed * speed, lookaheadMin, lookaheadMax)`
5. Apply behind-target recovery via temporary lookahead boost
6. Handle loop tracks with cyclic advance/projection
7. Ensure finite target fallback

Pass criteria:
- No target jumps to wrong branch
- No persistent behind-target condition
- Stable path progression

## 7. P2 Implementation Checklist
1. EMA filtered pose (`betaPos`, `betaHeading`, `betaSpeed`)
2. Compute errors:
   - `eHeading`
   - `ePathHeading`
   - `eCT` signed cross-track
3. Steering law:
   - `kH * eHeading + kCT * atan2(eCT, vSoft + speed) + kPH * ePathHeading`
4. Steering shaping:
   - low-pass using `alpha`
   - slew limit using `maxSteerStep`
5. Speed schedule:
   - turn-severity based `vRef`
6. Throttle smoothing + clamp

Pass criteria:
- No strong oscillation
- Smoothness trend up
- Progress stable
- Accuracy not degraded

## 8. P3 Implementation Checklist
1. Detect nearest blocking obstacle in forward corridor
2. State machine:
   - `path -> detour -> rejoin -> path`
3. Lock `activeObstacleId` and `detourSide` during pass
4. Generate detour reference from path tangent + lateral offset + forward push
5. Rejoin via blend over `rejoinTicks`
6. Timeout safety reset
7. Sequential obstacle handling (obstacle 1 then obstacle 2)

Pass criteria:
- Zero collisions
- No stuck at obstacle
- Successful rejoin and continued progression

## 9. Open vs Loop Track Policy
### Open Track
- Terminal-stop logic enabled near final segment
- Use start/end ambiguity guards

### Closed Loop
- Terminal-stop logic disabled
- Cyclic lookahead/projection and wrap-aware progress
- Continue circulating

## 10. Parameter Tuning Protocol
1. Change only 1-2 parameters per batch
2. Run all official tracks per batch
3. Compare median/average, not one lucky run
4. Keep only changes that improve 3-track aggregate
5. Stop long random sweeps at plateau; prefer targeted logic upgrades

## 11. Config Tuning Guide (How to Play With `CFG`)
### P1 Reference and Search
- `backWindow`: larger allows more backward candidates; too large can cause branch confusion near crossings.
- `forwardWindow`: larger looks farther ahead in segment candidates; too large can jump branches in dense geometry.
- `kLookSpeed`: increases lookahead with speed; high values reduce twitching but can cut corners.
- `lookaheadMin`: minimum target distance; too low can oscillate, too high can underfit tight turns.
- `lookaheadMax`: max target distance; high values may reduce accuracy in sharp sections.
- `behindTicksLimit`: lower triggers forward-boost sooner when target is behind.

Impact:
- Accuracy mostly from `forwardWindow`, `lookaheadMin/max`, `kLookSpeed`.
- Smoothness often improves with slightly larger lookahead, until corner-cutting starts.

### Pose Filter (EMA)
- `betaPos`: lower = more position smoothing, less noise, more lag.
- `betaHeading`: lower = smoother steering, less heading jitter, but slower response.
- `betaSpeed`: lower = calmer throttle, but delayed speed adaptation.

Impact:
- Smoothness most sensitive to `betaHeading`.
- Accuracy can drop if betas are too low (excess lag).

### P2 Steering and Speed
- `kH`: heading-to-target aggression; high values react fast but increase jerk.
- `kCT`: path-centering strength; high values reduce cross-track but can oscillate.
- `kPH`: tangent alignment; improves path shape adherence, especially on curves.
- `vSoft`: softens cross-track action at low speed.
- `maxSteerStep`: steering slew cap; lower improves smoothness, can hurt quick recovery.
- `kTurnSlow`: how much speed drops in turns.
- `turnRef`: when turn-based slowdown starts (lower = earlier slowdown).
- `vMin`: floor speed; too low risks stall, too high may hurt accuracy in sharp turns.
- `kV`: throttle response to speed error.
- `throttleAlpha`: throttle smoothing.

Impact:
- Accuracy mostly: `kCT`, `kPH`, `kTurnSlow`, `turnRef`.
- Smoothness mostly: `maxSteerStep`, `kH`, `betaHeading`, `alphaOffset`.

### P3 Obstacle Detour/Rejoin
- `obsLookDist`: forward distance to detect blockers.
- `corridorHalfWidth`: lateral path corridor used for blocking predicate.
- `Ndetect`: ticks before entering detour; higher avoids false triggers but can react late.
- `safetyMargin`: clearance added to obstacle radius.
- `detourForward`: forward push during bypass.
- `detourPathBlend`: blend toward original path during detour (higher = tighter bypass).
- `maxDetourFromProj`: max detour reach from projected path point.
- `maxLateralFromPath`: hard lateral detour cap.
- `rejoinTicks`: blend duration back to path.
- `rejoinCTThresh`: cross-track threshold to finish rejoin.
- `rejoinMinIndexAdvance`: required forward progress before rejoin exit.
- `modeTimeoutTicks`: failsafe reset.
- `vObsSafe`: speed cap near blocking obstacle.

Impact:
- Collision risk mostly: `safetyMargin`, `obsLookDist`, `Ndetect`.
- Accuracy loss near obstacles mostly: `detourPathBlend`, `maxLateralFromPath`, `detourForward`.

### Fixed Input Calibration
- `lookaheadScale`, `vMaxScale`, `vMaxCap`, `steeringScale`, `alphaOffset` remap UI-provided params.
- Use carefully for internal tuning; for strict submission interpretation, prefer minimal remapping.

### Open/Loop and End Behavior
- `endApproachDist`, `endStopDist`, `endStopHardDist`, `endStopMaxSteer` control open-track terminal stop.
- `startEndGuardDist`, `endArmTicks` prevent false start/end arming.
- `loopClosureAbsDist`, `loopClosureRatio` classify closed-loop tracks.

### Practical Tuning Order
1. P1 geometry first (`forwardWindow`, lookahead terms).
2. P2 stability/smoothness (`kPH`, `maxSteerStep`, `kH`, filters).
3. P3 obstacle path quality (`detourPathBlend`, `safetyMargin`, lateral caps).
4. Keep only changes that improve 3-track aggregate.

## 12. Scored Evaluation Template
Record per track:
- Accuracy
- Progress
- Smoothness
- Bonus
- Total
- Collisions
- Divergence flag
- Stuck flag

## 13. Plateau Strategy
When score stops improving with constants:
1. Add context-aware behavior (curvature-aware lookahead/speed)
2. Improve obstacle phase shaping (entry/rejoin)
3. Re-tune only small surrounding constants

## 14. Definition of Done
- Stable run on all required tracks
- Zero collisions in acceptance set
- Competitive aggregate score with consistent repeatability
- No regressions on reset/open/loop behavior
