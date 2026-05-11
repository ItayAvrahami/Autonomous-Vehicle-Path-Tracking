# Ottopia Robot Path Tracker PRD

## 1. Objective
Build a robust JavaScript path-following controller that achieves top score on official tracks by maximizing:
- Accuracy (low cross-track error)
- Progress (path coverage)
- Smoothness (low steering jerk)
- Completion bonus (>97%)

Hard constraint:
- Zero obstacle collisions (each hit = -600)

## 2. Scope
In scope:
- Path Mode (scored)
- Open and closed-loop tracks
- Obstacle avoidance and rejoin behavior
- Robustness to noisy pose observations

Out of scope:
- Mouse Mode scoring (debug only)
- Track-specific hacks

## 3. API Contract (Locked)
Controller must export:
- `computeLookaheadPoint(path, pose, lookaheadDist) -> { x, y }`
- `computeControl(pose, targetPoint, params, obstacles) -> { throttle, steering }`

Inputs:
- `path`: `[{x,y}, ...]`
- `pose`: `{x, y, heading, speed}` (noisy)
- `params`: `{lookaheadDist, vMax, kSteering, alpha}`
- `obstacles`: `[{x, y, r}, ...]`

Conventions:
- World frame coordinates
- Heading in radians
- Commands clamped to `[-1, 1]`

## 4. Scoring Model
Path Mode max = 2000 (+ completion bonus shown in UI total model)
- Accuracy: 900
- Progress: 700
- Smoothness: 400
- Completion: +400

Grade thresholds:
- S >= 1800, A >= 1500, B >= 1100, C >= 700, D >= 400

Penalties:
- Divergence (>15 m) multiplies score by x0.4
- Collision: -600 each

## 5. Official Tracks and What They Test
### S-curve
- Primary test: baseline path-following quality on curved geometry.
- Stress points: turn entry/exit, continuous cross-track correction, steering damping.
- Typical failure signal: corner cutting or oscillation.
- Main score impact: Accuracy and Smoothness.

### Figure-ish
- Primary test: local ambiguity and branch consistency near crossing/close segments.
- Stress points: local projection correctness, lookahead branch choice, rejoin discipline.
- Typical failure signal: wrong branch attraction, excessive detour width, late rejoin.
- Main score impact: Accuracy first, then Smoothness.

### Grand Prix
- Primary test: long-run consistency with multiple phases and obstacle sequencing.
- Stress points: obstacle 1 to obstacle 2 transition, state reset correctness, stability over time.
- Typical failure signal: cumulative drift, stuck after first avoidance, degraded second-half line quality.
- Main score impact: Accuracy stability over full run and zero-collision reliability.

## 6. Penalty Interpretation Per Track
Global penalties apply to every track:
- Accuracy penalty: average cross-track error increases.
- Smoothness penalty: steering jerk increases (second derivative behavior).
- Progress penalty: lower path coverage.
- Divergence penalty: if robot goes >15 m from path, total track score is multiplied by x0.4.
- Collision penalty: each obstacle hit deducts 600 points.

Track-oriented interpretation:
- S-curve: penalized mostly by corner-cutting (Accuracy) and steering oscillation (Smoothness).
- Figure-ish: penalized mostly by wrong-branch or wide bypass behavior (Accuracy), then jerk during correction.
- Grand Prix: penalized by accumulated tracking drift and any obstacle-contact event across long sequence.

## 7. Product Requirements
1. Stable forward target generation (no branch jumping on crossings)
2. Smooth and bounded steering/throttle commands
3. Deterministic obstacle handling (lock side, detour, rejoin)
4. Correct behavior on both:
   - Open tracks: stop near true final end
   - Closed-loop tracks: keep circulating, no terminal-stop logic
5. Recover from reset/teleport and path change

## 8. System Design
### P1: Reference Generation
- Local projection search only (window around nearest index)
- Speed-adaptive lookahead
- Forward interpolation along path
- Closed-loop support with cyclic lookahead

### P2: Tracking and Actuation
- EMA pose filtering
- Hybrid steering law (`eHeading + eCT + ePathHeading`)
- Smoothing + slew limiting for steering
- Turn-aware speed scheduling

### P3: Obstacle Avoidance
- Corridor-based blocking obstacle predicate
- State machine: `path -> detour -> rejoin -> path`
- Side lock per obstacle pass
- Blended rejoin target

## 9. Closed-Loop and Start/End Ambiguity Policy
- Detect loop by closure distance and closure ratio
- On loop tracks:
  - Disable terminal stop
  - Use cyclic projection/lookahead and wrap-aware progress detection
- On open tracks:
  - Keep terminal stop gates near final segment only
  - Guard against false start/end trigger

## 10. Validation Criteria
Accept a candidate only if:
1. Zero collisions
2. No stuck/circling failure (except intentional circulation on loop tracks)
3. No divergence
4. Strong median score across all official tracks (not single best run)

## 11. Risks
- Overfitting to one track
- Aggressive detour reducing smoothness/accuracy
- Excess damping reducing progress
- Hidden ambiguity around self-crossing geometries

## 12. Current Strategy
- Keep architecture fixed
- Tune in small steps (1-2 parameters at a time)
- Prefer geometry/context-aware improvements over global gain changes once plateau is reached
