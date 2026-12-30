---
code: LS05
title: "Architectural Layers and Composition"
date: 2027-01-22
type: lesson
threads: ["System / Backend", "Design", "SDE / Testing"]
authors: [Kris Jordan]
links:
    - 2026 slides: https://docs.google.com/presentation/d/1zrSXeC2PDdSrgvMrmGNqhQIFhI3UTWMXJtrQRduy1D8/edit?usp=sharing
    - 2026 recording: https://youtube.com/live/jUlZ_7-g6fg?feature=share
---

## Before the simulator (25 minutes)

- 10 min — Trace one CSXL event from the [Angular template](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/frontend/src/app/event/event-details/event-details.component.html) through its client, API and service to the database. Compare the same boundaries for short links. No installation needed.
- 10 min — Substitute an in-memory store. Predict what changes and which tests should still pass.
- 5 min — Explain the cost of one additional abstraction and when you would remove it.
