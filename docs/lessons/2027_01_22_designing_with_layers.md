---
code: LS05
title: "Architectural Layers and Composition"
date: 2027-01-22
type: lesson
threads: ["System / Backend", "Design", "SDE / Testing"]
authors: [Kris Jordan]
links:
    - Private slides: https://docs.google.com/presentation/d/1srkjTf4dMjHqi6x-4hD117oq9qxypF5Nvl9yhP6wh7E/edit
    - Stream: https://www.youtube.com/watch?v=8PM3HTZMnkA
    - 2026 slides: https://docs.google.com/presentation/d/1zrSXeC2PDdSrgvMrmGNqhQIFhI3UTWMXJtrQRduy1D8/edit?usp=sharing
    - 2025 Services: https://docs.google.com/presentation/d/1SLOB59m-zSyOqqkA3anx4zywn3X8SJJKnbP0G6vm_Ns/edit?usp=sharing
---

## Before the simulator (25 minutes)

- 10 min — Trace one CSXL event from the [Angular template](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/frontend/src/app/event/event-details/event-details.component.html) through its client, API and service to the database. Compare the same boundaries for short links. No installation needed.
- 10 min — Substitute an in-memory store. Predict what changes and which tests should still pass.
- 5 min — Explain the cost of one additional abstraction and when you would remove it.
