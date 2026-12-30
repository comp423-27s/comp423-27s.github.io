---
code: RD11
title: "Architectural Layers and Contracts (outline)"
date: 2027-01-15
due: 2027-01-21
type: reading
threads: ["System / Backend", "System / APIs", "Design"]
---

# Architectural Layers and Contracts

??? note "Why you're reading this"
    You’ll trace requests across the CSXL application. If two clients try to reserve the last seat, which layer can promise that only one succeeds?

!!! note "Spring 2027 outline"
    The reading is in development. The sources below are optional while the outline is under review.

For [January 22](../../../lessons/2027_01_22_designing_with_layers.md), trace an attempt to reserve the last seat in a CSXL event.

## Proposed sections

1. Follow the action through the component, client service, API, application service and database.
2. Specify inputs, outputs, preconditions, failure behavior and side effects at each boundary.
3. Locate validation, authorization and the transaction that preserves capacity.
4. Compare the cost of adding a layer with the cost of duplicating a rule across clients.

## Practice question

Two students each see one seat left. Which checks can the interface perform, and what must the server guarantee when both requests arrive?

## Suggested sources

- [Martin Fowler, Presentation Domain Data Layering](https://martinfowler.com/bliki/PresentationDomainDataLayering.html) — Map the three responsibilities to the CSXL request path.
- [MIT 6.005, Specifications](https://ocw.mit.edu/ans7870/6/6.005/s16/classes/06-specifications/) — Read the discussion of preconditions and postconditions. Write one promise a caller can rely on.
