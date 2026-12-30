---
code: TK06
title: "CSXL Short Links · Implementation (Part 2)"
date: 2027-02-19
due: 2027-02-25
type: task
threads: ["System / APIs", "System / Backend", "SDE / Testing"]
authors: [Kris Jordan]
---

# CSXL Short Links · Implementation (Part 2)

**February 19–25 · Paired.** Use the course TK06 starter, a local copy of CSXL with an Angular page, a working owner-scoped list and a temporary in-memory store. Everyone starts at the same checkpoint, even if their standalone TK05 implementation was incomplete.

!!! note "Course repository"
    The pair repository and submission links will be announced. Follow [RD27](../threads/teamwork/rd_code.md) for setup. Use demo identities and a single local server process. Restarting clears the temporary links. Do not deploy this feature or submit a PR upstream.

## Client contract

Sign in as a demo student using the [local setup guide](../threads/teamwork/rd_code.md). Once signed in, open `http://localhost:1560/course-links` directly. Inspect `frontend/src/app/course-links/course-links.component.ts` and the three `course_link.py` files under `backend/models`, `backend/api` and `backend/services`. Run `uv run --project backend python -m pytest backend/test/course_link_test.py` from the repository root.

| Operation | Expected behavior |
| --- | --- |
| GET `/api/course-links` | Provided. Return only the signed-in user’s links. Check this with two users. |
| POST `/api/course-links` | Create a link for the registered user. Return 201 and the link, 409 for a duplicate alias, or 422 for invalid input. |
| GET `/api/course-links/go/{alias}` | Public. Return a 307 redirect with a local Location header or 404 for an unknown alias. |

Example body: `{"alias":"meet","destination":"/events"}`. Use the supplied model. Aliases begin with a lowercase letter and contain up to 24 lowercase letters, digits or hyphens in total. Destinations are limited to `/events`, `/organizations` and `/about`. Reject extra fields, including caller-supplied ownership. Reuse the starter’s identity dependency for both private operations.

## Build and review

1. Run the provided list test together. Compare the store interface with the one you tested in TK05. Identify the boundary where a database could replace memory.
2. Implement creation and resolution in the service and routes. Keep HTTP translation in the router. Use the store’s atomic insertion and handle an alias conflict without overwriting the original record.
3. Use [RD27A](../threads/system/backend/reading-angular.md) to connect the Angular client’s create method. Verify that a successful response updates the list and a conflict leaves it unchanged. Follow the link from the browser.
4. Switch roles. Each partner reviews and reproduces a change made by the other. For delegated work, record the task boundary, what you corrected and what you verified independently.

## Evidence for February 25

- **Unit** — isolate the service and exercise a missing alias or conflict.
- **Integration** — use FastAPI dependency overrides with synthetic identities. Verify anonymous creation is denied and leaves state unchanged. Show that a second user cannot list the first user’s links.
- **Through the application** — create, reload, follow and attempt a duplicate. Check the redirect target and the unchanged original link. Distinguish a page reload from a server restart.

Submit the shared repository, tests and a short verification record with the reviewed diff and one design change since [Part 1](tk06_api_design.md). Each partner should be able to trace the whole flow on [QZ06](../quizzes/qz06.md).
