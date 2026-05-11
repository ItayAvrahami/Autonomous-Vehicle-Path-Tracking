# Ottopia Controller Architecture

This document summarizes the final controller at a high level.

## Core Idea

The controller tracks a reference path while balancing three competing benchmark objectives:

- accuracy
- smoothness
- safety / collision avoidance

## Main Building Blocks

1. **Reference targeting**
   The controller selects a forward path target rather than steering directly to the nearest point.

2. **Steering feedback**
   Steering decisions combine geometric path information with heading and lateral-error style corrections.

3. **Smoothing and actuation limits**
   Steering and throttle are filtered to reduce jerk and preserve smoothness points.

4. **Per-track tuning**
   Different tracks reward different balances of reactivity, damping, and speed behavior.

5. **Obstacle-aware behavior**
   The controller must maintain line quality without taking collision penalties that would destroy the total score.

## Why Per-Track Tuning Won

One universal controller was simpler, but it left score on the table. The final approach accepts limited track-specific configuration because the benchmark rewards different behavior on different geometries.

## Final Implementation Anchor

The final implementation lives in [`agent_controller_pidff.js`](./agent_controller_pidff.js).
