---
code: TK03
title: "Git Diagram Practice (ungraded)"
date: 2027-01-13
type: practice
threads: ["Tools / git"]
authors: [Kris Jordan]
---

Use this separate practice activity after the January 13 Git lesson. There is no submission or task score.

1. Draw commit A on `main`. Create and switch to `feature`, then commit B.
2. Switch back to `main` and commit C. Draw the graph and label both branches and `HEAD`.
3. Merge `feature` into `main` without a conflict. Predict the parents of the new commit. What changes if you delete the feature branch?

??? tip "Check your reasoning"
    The merge has parents C and B. The current branch is `main`, which points to the merge. Deleting the feature branch removes its label. B remains reachable through the merge.

Review the [Git study guide](../lessons/2027_01_20_quiz_0.md#from-tk03) for more practice.
