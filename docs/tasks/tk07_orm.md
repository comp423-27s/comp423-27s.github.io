---
code: TK07 
title: "CSXL Short Links · SQLAlchemy Persistence"
type: task
threads: ["System / RDBMS", "System / Backend", "SDE / Testing"]
authors: ["Kris Jordan"]
date: 2027-03-05
due: 2027-03-19
---

# CSXL Short Links · SQLAlchemy Persistence

**March 5–19 · Individual.** Start from the common TK07 checkpoint, which includes the working client, API, temporary storage and tests. Keep your paired TK06 repository separate. The starter and submission links will be announced. Do not deploy this training feature.

## March 5 · Establish a baseline

In class, open `/course-links` as a demo student. Create and follow a link. Run `uv run --project backend python -m pytest backend/test/course_link_test.py` and identify which checks depend on the memory store. Compare a browser refresh with a server restart. **No work is expected over spring break.**

## March 15–19 · Replace the storage implementation

Keep the [HTTP and browser contract](tk06_api_implementation_p2.md#client-contract) stable. Work on a branch using native SQLAlchemy, following the patterns in your CSXL checkout. Use only the course copy and a disposable local database with synthetic data.

1. Map a link using `EntityBase`, `Mapped` and `mapped_column`. Give aliases a database-enforced unique key and owners a non-null foreign key to `user.id`. Register the entity with the application metadata. Document how to create the table locally and how to reverse the change.
2. Replace the process-local store with request-scoped persistence via `backend.database.db_session`. Keep public links independent of private user details. Filter the owner’s list in the query. Explain where the transaction starts and ends.
3. Preserve a single winner when two users request the same alias. Catch the relevant uniqueness conflict, roll back before session reuse and preserve other database errors. Keep the original destination unchanged.
4. Replace memory-specific fixtures with isolated database fixtures. Preserve the previous behavioral checks. Verify successful writes in another session, verify denied and failed requests leave stored state intact, and check that a fresh operation still works after failure.
5. Exercise two competing writes using independent sessions in PostgreSQL. Show one winner, one conflict and one stored row. Explain why a preliminary availability check alone cannot guarantee this result.

## Evidence and review

Verify the full workflow from the browser after restarting the application. Use a second demo account to check ownership. Run the starter checks and demonstrate 100% statement coverage for the short-link service and route modules. Explain an invariant coverage alone cannot establish.

Submit your branch with the migration or setup steps, tests, observed results and one design tradeoff. Include a brief reflection in your final commit message. What did you expect? What evidence changed your understanding? What will you do differently next time?

[QZ07](../quizzes/qz07.md) covers this refactor. Your team project uses a separate CSXL checkout and begins March 15.

## Extra credit (5%)

You may instead migrate an individual copy of your paired TK06 implementation. Identify the exact starting commit and complete the same requirements independently. Keep your partner’s repository unchanged.
