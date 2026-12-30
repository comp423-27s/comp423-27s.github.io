---
code: RD10
title: "Decomposition and Separation of Concerns (outline)"
date: 2027-01-15
due: 2027-01-19
type: reading
threads: ["Design / Requirements", "System / Backend"]
---

# Decomposition and Separation of Concerns

??? note "Why you're reading this"
    On January 20, you’ll decide which part of an event system should prevent duplicate registrations. Think about which decisions could change independently and which rules must stay together.

!!! note "Spring 2027 outline"
    The reading is in development. The sources below are optional while the outline is under review.

For [January 20](../../../lessons/2027_01_20_class.md), compare a short-link service with CSXL event registration.

## Proposed sections

1. Identify the user goal and the rule that must hold after every operation.
2. Compare grouping code by processing steps with grouping it by decisions likely to change.
3. Describe each concept’s responsibilities, state, operations and invariants.
4. Use cohesion, coupling and the cost of change to decide when to combine or split responsibilities.

## Practice question

If event notifications switch from email to text, which part of the design should change? Which part still prevents duplicate registrations?

## Suggested sources

- [David Parnas, On the Criteria To Be Used in Decomposing Systems into Modules (PDF)](https://john.cs.olemiss.edu/~hcc/csci658/notes/localcopy/Parnas_Criteria_Decomposing.pdf) — Compare the two decompositions of the same indexing problem. Identify the decision hidden by each module.
- [CMU 15-214, Design and Information Hiding (PDF)](https://www.cs.cmu.edu/~aldrich/courses/15-214-13fa/slides/design-information-hiding.pdf) — Use the design examples to predict which changes would spread across modules.
