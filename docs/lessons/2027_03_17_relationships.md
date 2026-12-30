---
code: LS20
title: "Sprint 0 Kickoff and CSXL Angular Maintenance Lab"
date: 2027-03-17
type: lesson
threads: ["System / APIs", "System / Backend", "System / RDBMS", "SDE / Debugging", "Design / Requirements", "SDE / Code Review"]
authors: [Kris Jordan]
---

## In class (50 minutes)

- 5 min — Read the [project brief](../sprints/sp00-cfp.md) and compare your [onboarding traces](../threads/teamwork/rd_code.md).
- 10 min — Reproduce the event display below. Trace the value from the Angular template and client service through the HTTP request, FastAPI route, permission decision, service and database.
- 20 min — Each student makes a small change on a local practice branch and checks the result in the browser.
- 10 min — Exchange diffs. Reproduce a partner’s check, suggest one improvement in writing and explain your response aloud.
- 5 min — Identify a user to speak with before Friday. Ask about the last time they tried your proposed workflow. Record the obstacle without collecting private data.

## Maintenance exercise · How many seats remain?

Allow 60–90 minutes total, including class. Complete any remaining checks with your partner by the March 22 design session. This is individual practice with peer review. There is no separate grade, upload or upstream pull request.

### Reproduce and explain

Open an event with limited capacity as a local demo student. In the [reference template](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/frontend/src/app/event/event-details/event-details.component.html), the count can read “1 left.” Find the equivalent code at your revision. Compare the rendered text with the capacity and registration count in the Network panel. If your demo data lacks a one-seat case, use a local fixture. Keep real user data out of the exercise.

### Make a small change

Make the remaining capacity explicit. Show “1 seat left” or “2 seats left” as appropriate. Preserve the existing full, open and external registration states. Leave the server’s enrollment rules intact. If your revision already handles these cases, agree on an equivalent display change with staff.

### Verify and revise

Write a repeatable regression test with the setup, user action and expected text below. Use a component test if your checkout supports it, or record a browser test your partner can repeat with the same local fixtures.

| Demo event | Open event details and check |
| --- | --- |
| Capacity 10, nine registered | 1 seat left |
| Capacity 10, eight registered | 2 seats left |
| Capacity 10, ten registered | Existing full state, no remaining-seat count |
| External registration | Existing external registration label |

Show one case failing before the change and passing afterward. Run the other cases and explain your diff without an agent. Revise after review or explain why you kept the original change. What could happen if two people see the last seat at once? Identify where the server must enforce capacity.
