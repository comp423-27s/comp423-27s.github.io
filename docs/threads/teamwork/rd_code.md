---
code: RD27
title: CSXL.unc.edu Onboarding
date: 2027-03-05
due: 2027-03-17
type: reading
threads: ["Teamwork / Coordination", "System / Backend"]
---

# CSXL onboarding

??? note "Why you're reading this"
    The March 17 maintenance lab assumes you can open CSXL locally. Trace one action with demo data and bring the first setup problem you can reproduce.

Available March 5 for reference. Start together March 15. No preparation is due over spring break.

## Run the application locally

Use the [CSXL repository](https://github.com/unc-csxl/csxl.unc.edu) and the starter revision staff confirm for your team. Until then, use this [fixed reference snapshot](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/README.md) to explore the code and [setup instructions](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/docs/get_started.md). Follow the documentation at your assigned revision for setup and testing. Keep local configuration and credentials out of commits and agent prompts.

1. Open the development container. Confirm the database is local and disposable before initializing demo data. Never reset a shared environment.
2. Start the backend and frontend. Open the local site (the reference uses `localhost:1560`) as a demo student and navigate to an event. Check that the browser receives a successful response from your local API.
3. Run a focused check from the [testing guide](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/docs/testing.md). If blocked, report your revision, the failing step and a sanitized error. Pair on a working setup and retry on your own machine with staff.

## Prepare for March 17

Read the [authorization guide](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/docs/auth.md). Trace one user action from an Angular template through the client, route and service to the database. Bring the file names, the request you observed, and one prediction about what a different user could do. Use synthetic data throughout.

The [maintenance exercise](../../lessons/2027_03_17_relationships.md) starts in class on March 17. It is practice for the [team project](../../sprints/sp00-cfp.md), with no separate submission.
