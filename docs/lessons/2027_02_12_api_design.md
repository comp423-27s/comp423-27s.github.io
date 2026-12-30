---
code: LS10
title: "HTTP API Design and Typed Service Boundaries"
date: 2027-02-12
type: lesson
threads: ["System / APIs", "System / Backend"]
authors: [Kris Jordan]
links:
    - 2026 slides: https://docs.google.com/presentation/d/1rTiBQfSxXGlhlcaJJb0QYr8wYF8J1J_LYWRDTaIXKlk/edit?usp=sharing
---

!!! note "Spring 2027 proposed lesson"
    This plan is provisional. Earlier slides and recordings, when provided, are archived background material.

## In class (50 minutes)

- 15 min: HTTP contracts, methods, status codes, idempotency and OpenAPI.
- 10 min: distinguish type/schema validity from business validation and authorization, with optional model-tool arguments as an extension.
- 20 min: sketch a FastAPI endpoint with a Pydantic request and response, a mockable service, validation and a safe error path.
- 5 min: identify which checks belong in the service rather than in the prompt.

Reference: [Designing and evaluating AI workflows](../threads/system/ai-workflows.md).

[Review HTTP API design and testing](2027_02_24_quiz_2.md)
