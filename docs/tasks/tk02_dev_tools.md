---
title: "TK01–02 · Implementation and submission"
authors: [Kris Jordan]
---

<!--
Spring 2027 instructor revision notes (not part of the student-facing writeup):
- Retain the existing human-authored ADR, branching, fresh Dev Container rebuild, and manual acceptance tests. This task already teaches verifiable work.
- Before delegation, have students specify goal, allowed scope/non-goals, relevant files and at least two observable acceptance checks. Compare predicted and actual diffs; independently rebuild and test the real entry point.
- Replace the raw prompt/retry transcript requirement with a short, sanitized record: tool/harness/model if known, goal, important revisions and what was independently verified. Never commit raw conversations, secrets or personal data.
- Refresh the model-specific UI and outdated paid-plan wording once the free student entitlement and supported harness have been verified. Offer a supplied diff if AI access is delayed.
-->

!!! warning "Spring 2027 draft"
    This material is carried forward from the prior offering and is subject to revision. Spring 2027 enrollment, submission links, instructions and policies will be confirmed before use. Do not submit work using prior-term links.


## Implement the decision

This is the second part of [TK01–02](tk01_write_adr.md). Submit both parts together on **January 14**.

### Prelude

In the alternate timeline, you previously drafted an ADR to Synercast.io. Chad selected you for the job!

> Subject: Welcome + First Engineering Task
> 
> Internal Memo: Welcome to SynerCast.ai!!!
> 
> From: Chadwick P. Ledger, CEO (HBS)
>
> To: Engineering (You)
>
> Subject: Welcome + First Engineering Task
> 
> Hi and welcome!!!
> 
> First off, congratulations on joining SynerCast.ai, one of the most exciting and futuristic companies in the software space right now. Our leadership team is made up almost entirely of Harvard Business School graduates, which means we think very strategically and also very big picture.
> 
> Earlier this year, we made the bold decision to offshore engineering to the cloud. The idea was simple: if AI can write code faster than people, why slow things down with engineers? This freed us up to focus on what really matters—vision, alignment, and pitch decks.
> 
> Honestly, for a while, it was going great.
> 
> Recently, though, we’ve noticed a few small things:
> 
> * The app only runs on my laptop.
> * Sometimes it runs, but the weather is for a different state.
> * Fixing one bug often creates a different bug, which we assume is just how software works now.
> * Nobody is totally sure which files are "the real ones."
> 
> So anyway, welcome! You are now the Engineering Department.
> 
> To keep things simple, we are starting small. Your first task is to help us "professionalize" how we manage dependencies.
> 
> Right now, installing the project is kind of vibes-based.
> 
> We would like you to:
> 
> * Decide on a proper Python package manager for the project.
> * Use the short Architecture Decision Record (ADR) you wrote in your application explaining that choice.
> * Implement the ADR you wrote yourself, by offshoring whatever you need to the cloud.
> 
> We’ve been told by several very confident people on the internet that all the coolest new companies in Silicon Valley are using something called **"uv"**, so that is probably the right answer. That said, we still need something written down that explains *why* we’re doing it this way, in case an investor asks.
> 
> You do not need to add features or redesign anything. We just want something we can point to and say, "Yes, we have an engineering process now."
> 
> If you could commit that ADR and make sure it says we chose **uv**, that would be perfect.
> 
> Thanks,
> Chad
> CEO, SynerCast.ai

## Getting Started

Get started by accepting the following GitHub Classroom Assignment: **Spring 2027 Classroom link TBD**

!!! warning "Accept Invitation to Join COMP423 Spring 2027 Organization"
    After attempting to accept this first assignment, you may need to accept an invitation 
    to join our course organization. 
    
    To do so, in a different tab, log in to Github, navigate to <https://github.com/settings/organizations> and look for an invitation to join the organization.

Once your GitHub repository is created, you will need to clone it to your developer machine.

Open the project directory in VSCode. It should prompt you to reopen the project in a Dev Container. Accept the suggestion and wait for the dev container to download and install. Once it has, you should see "Dev Container: ..." in the bottom left corner of VSCode. All work in this course will be completed in Dev Containers.

## 1. Commit your decision

Run `python3 src/main.py` in the starter and record what happens. Check whether the missing dependency is `requests`. Create a branch named `adr001` from `main` and save your human-authored ADR in `docs/arch/`. Verify the branch name and commit the ADR alone with the message `doc: add adr001 use uv for dependency management`.

## 2. Delegate a bounded change

Before you ask your coding agent to make changes, write a [task contract](../threads/tools/code-agent/agent-task-contracts.md). Identify the goal, permitted files, non-goals, and at least two observable acceptance checks. Predict the files that should change. Refer to your ADR and ask the agent to explain the configuration.

The Dev Container must install uv and synchronize the project environment automatically on creation or rebuild. Keep the configuration minimal. Leave adding `requests` to you and leave the application logic unchanged.

Review the diff before rebuilding. Explain any difference from your prediction, check for unrelated edits and record important corrections. Wait for the agent to finish before accepting VS Code’s rebuild prompt.

## 3. Verify from a fresh environment

1. Rebuild the Dev Container. In a new terminal, confirm that `which uv` and `uv help` work. Inspect the dependency list in `pyproject.toml`.
2. Run `uv add requests` yourself. Inspect the direct dependency in `pyproject.toml` and the resolved dependencies in `uv.lock`. Check that the environment directory is ignored by Git.
3. Run `uv sync` and then `uv run python src/main.py`. Check for the Chapel Hill weather report. If the service times out, distinguish a network failure from an import failure and record what you could verify.
4. Commit the reviewed configuration, manifest and lockfile as `feat: implement uv per adr001`. In the commit body, summarize the tool and model if known, your goal, important corrections and verification results. Omit raw conversations, credentials and personal information.
5. Open a fresh checkout of your branch in a new Dev Container. Before manually installing anything, check that the environment already works with `uv run --no-sync python src/main.py`. A normal run can otherwise synchronize missing dependencies for you. If needed, fix the configuration, commit the correction and repeat your check.

## 4. Submit once

Record your expected and observed results, including the fresh-checkout result, in the repository README. Commit the evidence, switch to `main`, merge with `git merge --no-ff adr001`, and push. Verify that the remote history shows the decision before implementation and an explicit merge. Use the Spring 2027 submission link when announced. This repository is the single submission for both parts.

## Questions to be able to answer following this task:

* Where do my dependencies live in the directory structure for a project with a Python virtual environment?
* What file states what my project directly depends on?
* What file pins the exact versions of direct and indirect dependencies in a `uv` project?
* What command ensures my installed dependencies exactly match the project's pinned dependencies?
* How do I add a new dependency to a `uv` project? How do I remove it?
* How do I run commands so I’m sure they use the `uv` environment?
