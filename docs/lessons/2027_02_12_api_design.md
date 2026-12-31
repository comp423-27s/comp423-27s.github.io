---
code: LS10
title: "API Design, Validation, and Authorization"
date: 2027-02-12
type: lesson
threads: ["System / APIs", "System / Backend"]
authors: [Kris Jordan]
links:
    - Private slides: https://docs.google.com/presentation/d/11JNXZCX2lpHV4N0pv01DhY_k-0S_TjYCyY08iUyaGkM/edit
    - Stream: https://www.youtube.com/watch?v=K0GO_LAFRFo
    - 2026 slides: https://docs.google.com/presentation/d/1rTiBQfSxXGlhlcaJJb0QYr8wYF8J1J_LYWRDTaIXKlk/edit?usp=sharing
    - 2025 slides: https://docs.google.com/presentation/d/1Zq_z7ky97lfmAxHmKQZ04BS4-f3jw-l9irWK3NDIVtA/edit?usp=sharing
---

!!! note "Spring 2027 proposed lesson"
    This plan is provisional.

## API design (first 25 minutes)

- 5 min — Distinguish authentication (who is calling?) from authorization (may this caller cancel this registration?). Compare a missing identity with a signed-in student acting on someone else’s registration.
- 15 min — Sketch a FastAPI endpoint with typed inputs and outputs. Trace the trusted identity to the service and check ownership against the stored record. Distinguish malformed input from a forbidden action.
- 5 min — Predict the response and database state for an owner and a different student. Explain why hiding the cancel button alone cannot enforce the rule.

## Class simulator (last 25 minutes)

Coordinate with classmates and share what you learned in the [class project](../resources/syllabus.md#class-project-simulator-10).

Reference: [Designing and evaluating AI workflows](../threads/system/ai-workflows.md).

[Review HTTP API design and testing](2027_02_24_quiz_2.md)
