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

## API design (first 25 minutes)

- 5 min — Revisit [Wednesday’s HTTP contract](2027_02_10_class.md). Distinguish schema validation, business rules and authorization.
- 15 min — Sketch a FastAPI endpoint with a Pydantic request and response, a mockable service and a safe error path.
- 5 min — Explain which checks the service must enforce and how you would verify them.

## Class simulator (last 25 minutes)

Coordinate with classmates and share what you learned in the [class project](../resources/syllabus.md#class-project-simulator-10).

Reference: [Designing and evaluating AI workflows](../threads/system/ai-workflows.md).

[Review HTTP API design and testing](2027_02_24_quiz_2.md)
