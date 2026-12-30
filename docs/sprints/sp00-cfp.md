---
code: SP00
title: Call for Proposals
date: 2027-03-17
type: sprint
threads: ["Design / Requirements"]
authors: [Kris Jordan]
---

# Call for Proposals: CSXL

## Six weeks in CSXL

Form teams on **March 15**. Use your earlier [CSXL practice](../threads/teamwork/rd_code.md) to explore a fresh team checkout. On March 17, [interview users and investigate the current workflow](../lessons/2027_03_17_relationships.md). Start with a real user need and keep the scope small enough to test and revise both stories.

| Sprint | Dates | Due by the end of the sprint |
| --- | --- | --- |
| 0 · Design | March 17–29 | [Stories and wireframes](sp00-epic-stories.md) and [technical specification](sp00-api-spec.md) in one design document |
| 1 · Implementation | March 29–April 11 | [First story](sp01-one-story.md) working end to end, with evidence for the April 12 demo |
| 2 · Delivery | April 12–25 | [Second story and handoff](sp02-second-story.md) with [deployment evidence](sp02-z-deployment.md) |

**April 26** is for project closeout, reflection, and final exam preparation. The [final presentation and exam](../resources/syllabus.md#grading-criteria) will be scheduled separately.

!!! note "Spring 2027 planning draft"
    This semester's team project returns to [CSXL](https://csxl.unc.edu/), the Computer Science Experience Labs web application. The feature inventory, starter revision, team and submission details will be announced. AI use during development is distinct from AI in the product; LLM API calls are not required. If an approved feature benefits from an LLM, the course may provide a locally hosted model, subject to final decisions about access and infrastructure.

Choose a real problem for a CSXL user (students, course staff, or the CSXL team). Learn how the current system works, identify a useful gap, and prioritize two achievable user stories with clear acceptance criteria. Design for the existing application and its users; don't add AI solely to meet a perceived requirement.

Your team will design, implement, test, review, and demonstrate a maintainable feature in the CSXL codebase. Use synthetic/demo data for development and testing. Current repository: [unc-csxl/csxl.unc.edu](https://github.com/unc-csxl/csxl.unc.edu). The instructor will confirm which features and development environment are in scope before the project begins.

## Scope and relative difficulty

Prioritize a narrow, useful vertical slice over a large collection of features. Consider technical dependencies, user permissions, data changes, and a realistic plan to test and demonstrate the result. Optional model-dependent features must also have defined behavior when the model is unavailable, incorrect, or slow. The [required coding subscription](../resources/syllabus.md#required-ai-coding-subscription) is for development. Your feature does not need to call a model or use a third-party AI API.
