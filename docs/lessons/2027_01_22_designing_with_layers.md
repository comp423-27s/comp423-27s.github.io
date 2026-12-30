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

- 10 min — Trace a short link through the HTTP interface, service and storage layers. Identify which decisions belong in each layer.
- 10 min — Substitute an in-memory store. Predict what changes and which tests should still pass.
- 5 min — Explain the cost of one additional abstraction and when you would remove it.
