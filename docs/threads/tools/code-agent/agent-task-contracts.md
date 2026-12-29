# Agent Task Contracts and Repository Context

A coding agent is a colleague-like tool, not the owner of the engineering decision. A model generates and reasons; the harness manages context, tools, execution, constraints and persistent work. The same model may behave differently in different harnesses or environments.

## A bounded handoff

Before assigning work, write a short contract:
- Goal and context: relevant issue, ADR, files and architecture.
- Non-goals and allowed scope: paths, credentials and network access; no external side effects unless separately approved.
- Observable acceptance criteria: commands, example inputs/outputs and edge cases.
- Evidence: a small diff, passing checks, and remaining uncertainty.

Use repository-level `AGENTS.md` for durable layout, commands and invariants. Keep task-specific acceptance criteria in the issue. Reusable skills can capture a tested workflow; they are not permission to run arbitrary scripts. Work on small changes in isolated branches or worktrees; review and test before merging.

## Practice

Given a bug in a small course repository, predict the affected component, write a failing test, and give an agent the issue and explicit check. Review its diff for unnecessary edits and explain why the test fails before and passes after. Record the relevant human decisions and result, not raw conversation logs.

References:
- [VS Code: choose an agent harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses)
- [GitHub: customizing agents for your project](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-copilot-overview)
- [GitHub: reusable agent skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- [How AI Impacts Skill Formation (2026)](https://arxiv.org/abs/2601.20245)
