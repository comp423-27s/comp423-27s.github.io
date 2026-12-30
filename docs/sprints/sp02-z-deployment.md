---
code: SP02
title: Deployment Instructions
date: 2027-04-12
due: 2027-04-25
type: sprint
threads: ["System / Containers", "Teamwork / Coordination"]
authors: [Kris Jordan]
---

# Deployment Instructions

!!! warning "Spring 2027 staging setup pending"
    Do not run the previous offering's OKD provisioning, cherry-pick, database reset or deploy-key commands, and do not use its namespaces, hostnames or credentials. The current staging target and starter repository deployment workflow will be confirmed by course staff.

## Release-readiness checklist

1. Confirm your team has an authorized Spring 2027 staging namespace and the correct current repository, expected hostname, and least-privilege access. Do not invite unapproved users or create broad privileges.
2. Use an approved secret-management path. Never commit deployment keys, API tokens, model credentials, or files containing secrets.
3. Verify the CI checks and run the primary workflow and a negative case on synthetic data. Confirm runtime credentials, service configuration, database connectivity, and a health check in staging.
4. Show the deployment version, where to look for redacted failure diagnostics, and a practical rollback or feature-disable plan. Do not reset a database or deploy to production without course staff instructions.
5. Record the verified staged URL and evaluation results in your team's handoff.

Exact 2027 commands and resource details will be added once staff verify them. [Spring 2026 deployment instructions (archived reference only)](https://comp423-26s.github.io/sprints/sp02-z-deployment/).
