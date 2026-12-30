---
code: TK04
title: "Can You Trust Your Quality Checks?"
date: 2027-01-20
due: 2027-01-28
type: task
threads: ["Tools / Testing", "SDE / ADR", "Tools / Code Agent"]
authors: [Kris Jordan]
---

<!--
Spring 2027 instructor revision notes (not part of the student-facing writeup):
- Preserve the ADRs, formatting/lint, static typing, tests, coverage and student-owned acceptance checks.
- Replace raw prompt/model/iteration dumps with concise human decisions, material corrections and verification evidence, as suggested in TK02.
- Reuse or refine the starter's existing AGENTS.md: project layout, exact tooling commands, invariants and scope, not secrets or permission grants. Compare the same checks in the Dev Container and CI; show a failing check and the corrected passing result.
- Present isolated task branches and review as an extension of the existing git and verification workflow, not a new grade category.
-->

# Can You Trust Your Quality Checks?

**Due January 28 · Individual.** Start with the course quality-check starter. A teammate says the checks are green. Your job is to show which defects each check can catch, find one that slips through and improve the workflow.

!!! note "Spring 2027 starter"
    The assignment repository and hand-in link will be announced. The starter includes a small alias validator, a test suite and development dependencies. Keep this work separate from CSXL.

## 1. Establish a baseline

Use one branch for this task. Read the starter contract and predict the result of each command. From the project root, run:

~~~bash
uv sync
uv run ruff format --check .
uv run ruff check .
uv run mypy src
uv run pytest --cov=src --cov-report=term-missing
~~~

Record each exit status and the first useful diagnostic. The starter has a lint violation, a type error and a behavioral regression. Explain why a formatter, a linter, a type checker and a test suite can disagree about the same program. Fix the three defects one at a time and rerun the relevant check. Preserve the public behavior specified in the README.

## 2. Challenge the green result

Find an input that violates the written contract and still passes the original suite. Write a failing regression test before fixing the code. Show the failure and the corrected result. Explain why coverage alone could not establish correctness.

## 3. Make one engineering decision

Write **ADR002** in your own words, up to 200 words. Choose one improvement to the workflow, such as when to run a check or how CI should handle a failure. Compare two options, name a cost and specify an observable acceptance check. Commit the decision before implementing it. No separate ADRs or forced merge shapes for individual tools.

Give your agent a bounded [task contract](../threads/tools/code-agent/agent-task-contracts.md) for the improvement. Review its diff and reject weakened checks. Update the README and refine the starter’s AGENTS.md with the commands, scope and invariants.

## 4. Verify and submit

From a fresh Dev Container, verify the lockfile with `uv sync --locked` and repeat all four checks. Compare with CI, or run its exact commands locally if hosted CI is unavailable. Confirm the IDE reports a defect you can reproduce on the command line. Exchange one diff with a classmate and explain your response to their feedback.

Submit one repository with ADR002, the regression test and a compact table of defect, prediction, observed evidence and correction. Include the agent’s contribution and any material correction. Omit raw transcripts and credentials. Be ready to explain an undetected defect on [QZ03](../quizzes/qz03.md).
