---
code: SP01
title: One Story End-to-End
date: 2027-03-29
due: 2027-04-11
type: sprint
threads: ["Teamwork / Coordination", "SDE / Code Review", "SDE / Testing"]
authors: [Kris Jordan]
---

!!! warning "Spring 2027 draft"
    This material is carried forward from the prior offering and is subject to revision. Spring 2027 enrollment, submission links, instructions and policies will be confirmed before use. Do not submit work using prior-term links.


# Sprint 1 - One Story End-to-End

The goal of this sprint is to have your primary story working end-to-end in the CSXL codebase. Additionally, your team will get into the flow of performing Pull Requests and Code Reviews for one another and keeping your project board updated to reflect the status of ongoing work.

## Expectations

* One story end-to-end
* Project Management Standards
* PR/CR Workflow Enforced from `main`

## Your Primary Story

Focus on your team's most valuable user story. Your goal is to have this working and interactive from the front-end all the way to the back-end. In this first week, your focus is orienting yourself with existing code and finding where your team's work will fit into it. Since this is a larger code base than in most prior courses you have taken, you can find examples of most things are trying to accomplish by a combination of (a) looking around at other areas of the application and (b) engaging with curiosity using an agentic AI.

### Back-end API and data models

Read the current CSXL repository's [developer docs and getting started guide](https://github.com/unc-csxl/csxl.unc.edu) before changing anything. In particular, orient yourself in the existing `backend/api`, `backend/models`, `backend/entities`, `backend/services`, and `backend/test` structure. Identify a similar existing feature and follow its conventions rather than assume the previous course project's paths or commands.

Start with the routes and data models necessary for your first story. Keep HTTP handling separate from service/business logic, validate data and enforce the appropriate per-role/per-resource permissions in the backend. Exercise the contracts through tests and the generated OpenAPI documentation. Use the course-confirmed development setup and synthetic local database. Never run data resets or migrations against production or unverified staging.

If new frontend types or API bindings are needed, follow the pinned CSXL revision's documented process rather than last term's LearnWithAI commands.

### Front-end

How your team's front-end is organized will be highly dependent upon your feature and story. You should find your way to the components you are likely to integrate with. It is likely you will want entirely new front-end router; to see how this is accomplished, take a look at how other features work in the codebase and find relevant examples to work off of. 

Since frontend web development is more the concern of COMP426, and state of the art modern AI Agents are available to you , we expect most teams' frontend code will involve significant generative assistance.

Use an available course-supported coding assistant, with a bounded task contract and independently reviewed diffs. Use your [course subscription](../resources/syllabus.md#required-ai-coding-subscription). No additional purchase is required. Prefer small task branches and verify results with tests and the actual user-facing workflow.

Branching early and committing often will help you avoid digging a hole you can't get back out of when using an agent to implement an ADR or plan that you have written for front-end functionality.

If you arrive in office hours with code for your feature which you cannot explain, the TAs are instructed to help you revert back to a working commit, or your `main` branch, and ask you to try starting over while thinking about strategies for working on a smaller task at a time.

## Team Project Management

You are expected to utilize the project management tools of a GitHub Project Board, Issues, and PRs for the remaining sprints of the course:

1. Maintain your Project Board with cards linked to issues, assigned to team member(s), with descriptive titles for all cards/issues
2. Perform work on branches off of `main`
3. Perform pull requests with well written titles and messages and request code reviews from team members
4. Make effortful and helpful code reviews for your team mates, helpfully maintaining high standards of code
5. Merge approved PRs into `main` with merge commits

## PR/CR Settings

Let's setup your GitHub repository!

One member of your team should accept the project on Github Classroom and **name your team "Team A1"** (replace A1 with your assigned table in Carroll): **Spring 2027 Classroom link TBD** - double check your table to be sure you do not accidentally create the wrong team name. Other members of the team should join this team.

Everyone on the team is encouraged to setup branches to avoid confusion:

1. Remove the `origin` remote (`git remote rm origin`)
2. Establish your team's repository as the new `origin` (`git remote add origin <your repo>`)
3. Establish the official repository as `upstream` (`git remote add upstream https://github.com/unc-csxl/csxl.unc.edu.git`)
4. Go ahead and push `main` to `origin`

!!! note "Spring 2027 repository safeguards"
    Course staff will confirm the organization plan and intended repo visibility before teams start. Ordinary GitHub Free organizations cannot enforce rulesets on private repositories. Do not make a private student repository public or purchase a plan to enable them. Retain the same peer approval and passing QA process even if technical enforcement is pending.

A member of the team should setup the branch protection rules for `main` in your team repository, once course staff verify availability. In your team's final project repository, navigate to:

1. Settings
2. Go to Branches and add branch Ruleset
    1. Ruleset name: `main`
    1. Enforcement status: `Active`
    1. Targets, Add Target, select **Include default branch**
    1. (Check) Restrict deletions
    2. (Check) Require a pull request before merging
        1. (Check) Require approvals: 1 required
        2. (Check) Dismiss stale pull request approvals when new commits are pushed
        3. (Check) Require approval of the most recent reviewable push
        3. (Check) Require conversation resolution before merging
    3. (Check) Require status checks to pass
        1. Add Check, search for `qa` and add it
    6. Save Changes with `Create`

When enforcement is available and verified, your team repository protects `main` and requires Pull Requests, Code Reviews, and passing Continuous Integration to merge. Until then, these are required team procedures, not a claim about technical enforcement. This workflow is representative of many industrial workflow settings.

## Project Board

Agree on **one** member of your team should establish a project board for your team.

1. Begin by opening you your team repo page on GitHub. 
2. Be sure you do this **from your team's repository page**! From this page, click the `Projects` tab. Click `New Project`. 
3. From the pop-up with templates, select `Featured` and then select the `Kanban` template. 
4. Name the project "Team XN Project Board", where XN is your table. 
    1. Uncheck the box "Import items from repository"
5. Finally, press the ellipses `...` in the top right corner, beneat your profile photo, and select **Settings**. 
6. Click **Manage Access** and under "Invite Collaborators", search for your team, select it, make the role Admin, and click Invite.
5. After completing these steps, other members of your team should verify they are able to access the team project board by going to the repository on GitHub, clicking the Projects tab, seeing the project show up there and able to navigate to it.

Toward the end of project management expectation #1, Maintain your Project Board with cards linked to issues, assigned to team member(s), with descriptive titles for all cards/issues, here is what we will look for in the grading of this sprint:

1. All project board titles are descriptive
2. Some cards are in states beyond the Backlog/Ready columns (and accurrately reflect progress)
3. All cards beyond Ready are assigned to one or more specific team members
4. All cards beyond Ready are linked to a Github Issue

Set up your project board at the March 29 kickoff. Bring your first working version to the April 2 lab and verify it in the April 9 lab. The story is due April 11, before the April 12 demo.

## Sprint 1 reflection

At the April 12 demo, each teammate should be ready to discuss one decision using evidence from the sprint. What did you expect? What evidence changed your understanding? What will you do differently next time? Record one change on the Sprint 2 board.

## Acceptance evidence (proposed)

Demonstrate the primary story end-to-end in a test environment. Provide executable acceptance checks and integration tests using synthetic data, including a known failure or unauthorized request. If the feature includes an approved optional local model, use fake responses for ordinary tests and a separate small evaluation set (approximately 6–10 synthetic cases) for model-dependent behavior; report the configuration, pass rate, failures, and response latency. A teammate should independently reproduce one case and review the diff. In the first pull request, link one acceptance check, state what would make you refuse to merge, and explain the final merge decision. Avoid requiring real student records or live course credentials.
