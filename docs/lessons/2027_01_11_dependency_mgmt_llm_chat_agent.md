---
code: LS02
title: "Development Environments, Containers, and Reproducibility"
date: 2027-01-11
type: lesson
threads: ["Tools / IDE", "System / Containers", "Tools / Code Agent", "SDE / ADR"]
authors: [Kris Jordan]
links:
    - 2026 slides: https://docs.google.com/presentation/d/1ShzMGnhVumS_w34knxwcjK8vzJNafDTPTXhlrMoCcFI/edit?usp=sharing
    - Stream: https://www.youtube.com/watch?v=6305170pIU8
---

## In class (50 minutes)

- 10 min — Compare your [ADR checkpoint](../tasks/tk01_write_adr.md) with a classmate’s. Explain why the project uses uv.
- 15 min — Distinguish an image, a running container, a mounted workspace and a Python virtual environment. Trace the [Docker setup](../threads/system/containers/docker.md).
- 10 min — Specify a minimal change, allowed files and two observable checks before delegating. Review [agent task contracts](../threads/tools/code-agent/agent-task-contracts.md).
- 15 min — Inspect the proposed diff and test a fresh build. Identify what must be committed so a teammate can [reproduce the result](../tasks/tk02_dev_tools.md).
