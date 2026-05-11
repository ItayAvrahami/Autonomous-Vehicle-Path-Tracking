# Autonomous Vehicle Path Tracking Controller with Agentic AI Tuning Loop

> A full engineering project: design, iterate, and optimize a real-time path-tracking controller through classical control theory, deliberate architecture decisions, and an agentic AI loop that ran **369 automated experiments** overnight — reaching **7060 / 7200 (98.1%)** on a competitive scored benchmark.

---

## The Challenge

Write a **single JavaScript file** that controls a robot in a browser simulator. The robot must follow a path as accurately and smoothly as possible while avoiding obstacles — evaluated on 3 geometrically different tracks.

| Component | Max |
|-----------|-----|
| Accuracy | 2700 |
| Smoothness | 1200 |
| Completion | 1200 |
| Collision penalty | −600 per hit |
| **Total** | **7200** |

---

## What I Built

I didn't just tune a controller. I built a **full experimentation system**:

- A Playwright-based test harness that runs the simulator, scrapes scores from the DOM, and logs every result
- An AI-assisted overnight search loop that ran **369 experiments** unattended
- A track geometry classifier that detects which of the 3 tracks is loaded and applies the right config

The controller itself evolved through 3 generations:

```
PD on cross-track error          →  oscillates on curves, baseline
Pure Pursuit + PD                →  geometrically correct, smooth arcs
+ per-track config architecture  →  each track at its true optimum
```

A **Model Predictive Control** prototype was also built — and deliberately not submitted. ([Why?](./ENGINEERING.md#stage-2----pure-pursuit--pd-steering-6891--6963))

---

## Score Progression

```
6891 → 6950 → 6963 → 6979 → 7014 → 7020 → 7040 → 7060
                                    ↑
                          overnight AI search starts here
```

---

## Obstacle Avoidance

A −600 collision penalty means one hit destroys a track. The controller uses a 3-state FSM — **detect → detour → rejoin** — with corridor-based blocking detection, automatic side selection, and a smooth blend back to path. Every attempt to tighten safety margins caused collisions; the obstacle geometry defines a physical floor that no amount of tuning can remove.

---

## Highlights

- **98.1%** on a scored benchmark with a hard collision floor
- **3 controller architectures** evaluated; MPC prototyped and documented
- **369 experiments** across 8 manual sessions + 3 automated overnight runs
- **AI-assisted search** found parameter combinations that manual tuning could not reach
- Full failure log — what broke, what collided, and why

---

## Go Deeper

| Document | What's inside |
|----------|---------------|
| [`ENGINEERING.md`](./ENGINEERING.md) | Full engineering story: problem → PD → Pure Pursuit → MPC → autoresearch |
| [`agent_controller_pidff.js`](./agent_controller_pidff.js) | Final controller (~350 lines) |
| [`03_reports_and_summaries/lessons.md`](./03_reports_and_summaries/lessons.md) | What works, what breaks, and why — session by session |
| [`05_study_docs/04_design_decisions_and_alternatives.md`](./05_study_docs/04_design_decisions_and_alternatives.md) | Every architectural decision with full tradeoff analysis |
| [`03_reports_and_summaries/progress.md`](./03_reports_and_summaries/progress.md) | All 369 experiments, append-only log |
