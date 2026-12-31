---
code: LS04
title: "Agent Delegation and Acceptance Criteria"
date: 2027-01-15
type: lesson
threads: ["Tools / Code Agent", "SDE / Testing", "SDE / Code Review"]
authors: [Kris Jordan]
links:
    - Private slides: https://docs.google.com/presentation/d/1kT-C3uO6if9n9tXozZPVlXRmktFsuZdu1KeceUHJVw4/edit
    - Stream: https://www.youtube.com/watch?v=IDOYK8Fijjk
    - 2026 Agents: https://docs.google.com/presentation/d/1ShzMGnhVumS_w34knxwcjK8vzJNafDTPTXhlrMoCcFI/edit?usp=sharing
    - 2026 Acceptance: https://docs.google.com/presentation/d/1JFTzLQooLN_eZmAGbxHG_WUrpZ3UDHbd8UbRuYLpkfc/edit?usp=sharing
---

## Before the simulator (25 minutes)

- 5 min — Revisit one change from [TK01–02](../tasks/tk01_write_adr.md). Distinguish the model from the tools, context and permissions available to it. Which claim could a clean checkout disprove?
- 10 min — Specify expected behavior for a short link and an unknown alias. Predict a minimal diff and bound the agent’s permissions.
- 10 min — Review a proposed change in pairs. Run a check independently and explain what remains uncertain.
