---
code: TK01–02
title: "Dependency Management: From Decision to Verification"
date: 2027-01-08
due: 2027-01-14
type: task
threads: ["SDE / ADR", "Tools / IDE", "Tools / git", "Tools / Code Agent"]
authors: [Kris Jordan]
---

# Dependency Management: From Decision to Verification

**One submission · January 14.** A teammate can run the weather app in an existing container. A fresh checkout cannot import a dependency. How will you know your fix travels with the repository?

## January 8 · Decide

Read [RD05](../threads/sde/adr/rd_documenting_architecture_decisions.md). The team has standardized on uv for this exercise. Compare one consequential tradeoff with Poetry using [uv’s project documentation](https://docs.astral.sh/uv/concepts/projects/) and [Poetry’s basic usage guide](https://python-poetry.org/docs/basic-usage/). You do not need to install both tools.

Write ADR001 yourself in at most 200 words. Name the constraint, decision, one cost, and a change in circumstances that would lead you to reconsider. Cite the evidence you used. You may ask an agent to clarify terminology. Own the analysis and wording.

## January 11 · Review

Bring your draft to class. Have a partner challenge one assumption. Revise or defend it, then explain what a fresh checkout would have to demonstrate. This checkpoint has no separate submission.

## January 14 · Verify

Follow the [implementation and submission steps](tk02_dev_tools.md). Keep the decision and implementation in separate commits on one branch. Submit the repository once with your ADR, the reviewed change and the results of the fresh-checkout test.
