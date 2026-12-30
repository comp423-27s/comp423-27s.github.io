---
code: LS02
title: "Dependency Managers, Agent Task Contracts, and Reproducibility"
date: 2027-01-11
type: lesson
threads: ["Tools / IDE", "Tools / Code Agent", "SDE / ADR"]
authors: [Kris Jordan]
links:
    - 2026 slides: https://docs.google.com/presentation/d/1ShzMGnhVumS_w34knxwcjK8vzJNafDTPTXhlrMoCcFI/edit?usp=sharing
---

!!! note "Spring 2027 proposed lesson"
    This plan is provisional. Earlier slides and recordings, when provided, are archived background material.

## Learning objectives

- Distinguish a model from its harness, workspace, context, tools and permissions.
- Convert a human-authored ADR into a bounded engineering task with acceptance checks.
- Explain why a reproducible Dev Container, lockfile and git branch make automated work safer.

## In class (50 minutes)

- 10 min: dependency manager and reproducibility review.
- 10 min: compare read-only exploration and implementation sessions, including local vs isolated worktree/cloud tradeoffs.
- 20 min: pairs draft a task contract, predict files/checks, delegate one change, inspect the diff.
- 10 min: compare predictions to results; identify a test the agent could not establish by inspection.

Reference: [Agent task contracts and repository context](../threads/tools/code-agent/agent-task-contracts.md).

## Prior-term objectives for reference

Learning Objectives:

1. Differentiate between a large language _model_ (LLM) and _runtime / inference engine_.
2. Understand that today's large language models guess likely next tokens given an input context in an inference loop until a stop token, or other condition, is encountered.
3. Explain how a chat-like system is layered on top of a large language model.
4. Understand how a context window impacts the  quality of output tokens emitted.
5. Explain what tool calling means to today's AI agents.
6. Explain, at a high level, what context engineering means in a developer agent workflow.
