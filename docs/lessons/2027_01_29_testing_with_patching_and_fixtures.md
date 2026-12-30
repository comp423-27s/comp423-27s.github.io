---
code: LS07
title: "Mocking, Patching, and Fixtures"
date: 2027-01-29
type: lesson
threads: ["SDE / Testing"]
authors: [Kris Jordan]
links:
    - 2026 slides: https://docs.google.com/presentation/d/1JZK6I16yDj2M2riiOE_rOcIuSJW0H0ThWSto2OOH4Rk/edit?usp=sharing
    - 2026 recording: https://youtube.com/live/61-xvP3FyvY?feature=share
---

## Before the simulator (25 minutes)

- 10 min — Trace where Python looks up a dependency. Predict the effect of patching the wrong name.
- 10 min — Isolate storage with a fixture. Run the tests in a different order and check for shared state.
- 5 min — Demonstrate a false positive and repair the check.
