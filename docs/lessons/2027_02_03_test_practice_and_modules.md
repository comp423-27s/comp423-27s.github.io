---
code: LS08
title: "Intentional Debugging Strategies"
date: 2027-02-03
type: lesson
threads: ["SDE / Debugging", "SDE / Testing", "Tools / Code Agent"]
authors: [Kris Jordan]
links:
    - 2025 debugging lesson: https://comp423-25s.github.io/meetings/2025_03_07/
---

## After the quiz (30 minutes)

- 5 min — Reproduce a failing lookup after restarting the shortener. Capture the input, expected output and observed output.
- 10 min — Follow the stack trace and use a breakpoint or log to distinguish a write failure from a read failure. Predict what each hypothesis implies.
- 10 min — Compare an agent’s diagnosis with the evidence. Write a regression test that fails before the fix and passes afterward.
- 5 min — Brief a teammate on the cause, the evidence and one remaining uncertainty. Apply this process to [TK05](../threads/sde/testing/tk_testing_storage_final.md).
