# Ottopia Experiment Summary

This file compresses a long experiment history into the handful of changes that mattered most.

## Starting Point

- Baseline score: **6891 / 7200**
- Final score: **7060 / 7200**
- Total gain: **+169 points**

## Major Lessons

1. **Architecture mattered more than endless micro-tuning**
   The shift toward track-specific configuration produced a large step up relative to many small single-parameter tweaks.

2. **Some promising ideas failed immediately under collision pressure**
   Several integral/feed-forward variants looked reasonable conceptually but broke badly on real benchmark behavior.

3. **Smoothness improvements could destroy accuracy if pushed too hard**
   More filtering or stronger steering limits often improved one score component while damaging another.

4. **The best improvements were usually conservative, not dramatic**
   The final gains came from stable combinations that preserved performance across all tracks rather than extreme changes.

## Pivotal Moments

- Baseline controller established the 6891 score floor.
- A sequence of per-track and smoothing refinements lifted the score into the low 7000s.
- Fine-tuning around steering/throttle behavior produced incremental gains near the ceiling.
- The final controller reached **7060 / 7200** and became the publishable result.

## Where To Read More

- [`01_outputs/run_pidff_results.md`](./01_outputs/run_pidff_results.md)
- [`03_reports_and_summaries/lessons.md`](./03_reports_and_summaries/lessons.md)
- [`05_study_docs/01_project_summary.md`](./05_study_docs/01_project_summary.md)
