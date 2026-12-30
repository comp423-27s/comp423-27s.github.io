---
code: TK06
title: "CSXL Short Links · API Design (Part 1)"
date: 2027-02-10
due: 2027-02-18
type: task
threads: ["System / APIs", "Design"]
authors: [Kris Jordan]
---

# CSXL Short Links · API Design (Part 1)

**February 10–18 · Individual sketch, then paired design.** Add short links to a course copy of CSXL. A student wants to share a memorable link to an XL page and see which links they created.

## February 10–14 · Sketch a contract

After QZ04, sketch the three operations below independently. Bring the sketch on February 15. Budget about two hours, including a trace of an existing CSXL route. There is no extra submission.

- **Create.** A registered demo user chooses an alias and a local destination. Only one link can claim an alias, even across users.
- **Follow.** Anyone opening a known alias is redirected to its destination. Missing aliases have a predictable failure.
- **List mine.** A registered user sees only their own links. The server derives identity from the authenticated session.

Use the [CSXL setup and code trace](../threads/teamwork/rd_code.md). Read the registered-user dependency and one service before proposing a design. Keep all work local with synthetic accounts. No deployment, external URLs, admin listing, expiration or model integration is required.

## February 15 · Reconcile with your partner

Compare sketches before involving an agent. Agree on the HTTP method and path, inputs, response body or redirect, status, permission rule, state changes and one failure example for each operation. Show how one action travels from the Angular page to FastAPI, a service and temporary storage.

Align with the [Part 2 client contract](tk06_api_implementation_p2.md#client-contract). Explain one alternative you considered and one constraint that shaped your choice. Decide where to enforce a valid destination, ownership and alias uniqueness. What must remain unchanged if two users choose the same alias?

## February 17–18 · Critique and submit

Review another pair’s contract aloud and in writing using [I like, I wish, I wonder](../resources/syllabus.md#peer-reviews). Walk through an invalid request and a denied operation. Record one revision you made or declined and why.

Submit one shared design with both initial sketches, the reconciled contract, a request and response example for each operation, acceptance checks and the feedback response. **No implementation is due in Part 1.** The submission link is forthcoming. Both partners should be able to defend the design on [QZ05](../quizzes/qz05.md).
