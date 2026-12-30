---
code: RD13A
title: "Systematic Debugging and Evidence (outline)"
date: 2027-01-29
due: 2027-02-02
type: reading
threads: ["SDE / Debugging", "SDE / Testing"]
---

# Systematic Debugging and Evidence

??? note "Why you're reading this"
    For TK05, you’ll explain a failure and show how you verified the fix. Practice choosing an observation that could prove your first explanation wrong.

!!! note "Spring 2027 outline"
    The reading is in development. The sources below are optional while the outline is under review.

Prepare for the [February 3 debugging lesson](../../../lessons/2027_02_03_test_practice_and_modules.md) and TK05.

## Proposed sections

1. Reproduce a failed lookup. Record the smallest input, expected result and actual result.
2. Compare a wrong URL with a lost write. Predict a different observation for each explanation.
3. Follow the request in the Network panel, then select a breakpoint or log that distinguishes the hypotheses.
4. Challenge an agent’s diagnosis and verify the cause with a failing then passing regression test.

## Practice question

A link works until the server restarts. What observation would make you stop investigating storage and inspect the browser request instead?

## Suggested sources

- [MIT 6.005, Debugging](https://ocw.mit.edu/ans7870/6/6.005/s16/classes/11-debugging/) — Start with reproducing the bug and testing hypotheses.
- [Chrome DevTools, Inspect network activity](https://developer.chrome.com/docs/devtools/network/) — Focus on recording requests and inspecting their headers, response and initiator.
