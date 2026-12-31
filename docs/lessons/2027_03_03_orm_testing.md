---
code: LS17
title: "Database Testing and Transaction Isolation"
date: 2027-03-03
type: lesson
threads: ["System / RDBMS", "SDE / Testing"]
authors: [Kris Jordan]
links:
    - Private slides: https://docs.google.com/presentation/d/1CNfy21mi9FEePOYUAfotUDI8RAiF-uMLBs4UXhOiWoE/edit
    - Stream: https://www.youtube.com/watch?v=z2TokNv4eg0
    - 2026 slides: https://docs.google.com/presentation/d/1Fem-fV2i7WIghI3amOyzaEeYt7LaPJgMkGpzE7P34XE/edit?usp=sharing
---

## After the quiz (30 minutes)

- 10 min — Arrange an isolated database fixture and exercise a service through a real session.
- 10 min — Use two sessions to reason about visibility, conflicting writes and rollback. Distinguish test isolation from transaction isolation.
- 10 min — Verify that a failed operation leaves no partial state. Explain which bug a mocked session would miss.
