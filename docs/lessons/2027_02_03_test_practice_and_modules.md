---
code: LS08
title: "Debugging from the Browser to the Service"
date: 2027-02-03
type: lesson
threads: ["SDE / Debugging", "SDE / Testing", "Tools / Code Agent"]
authors: [Kris Jordan]
links:
    - Private slides: https://docs.google.com/presentation/d/1XuvRPNT-hpAhwK7YOU9ecb1h8vbpNwAQfe0mQEc0Se0/edit
    - 2025 debugging lesson: https://comp423-25s.github.io/meetings/2025_03_07/
    - Stream: https://www.youtube.com/watch?v=6nIHSDFgya8
    - 2025 slides: https://docs.google.com/presentation/d/15Gd6nubHB4aetaE6iFW39TlExwb8GFfFQ_xciopqNFI/edit?usp=sharing
---

## After the quiz (30 minutes)

- 5 min — Confirm your [local CSXL check](../threads/teamwork/rd_code.md) or flag a blocker. Reproduce a missing short link in a class demo. Record the expected result and open the Network panel in browser developer tools.
- 10 min — Inspect the request path, status and response. Predict how a wrong URL would differ from lost data after a restart. Trace the request to a service breakpoint or log and test your prediction.
- 10 min — Compare an agent’s diagnosis with the evidence. Write a regression test that fails before the fix and passes afterward.
- 5 min — Brief a teammate on the cause, evidence and remaining uncertainty. Apply the same process to [TK05](../threads/sde/testing/tk_testing_storage_final.md).
