---
code: RD06
title: "Review AI-generated Code"
date: 2027-01-11
due: 2027-01-13
type:  reading
threads: ["SDE / Code Review", "Tools / Code Agent"]
authors: [Kris Jordan]
---

# Review AI-generated Code

??? note "Why you're reading this"
    An agent can report success after installing a dependency only in its own container. Before submitting TK01–02, decide what evidence would convince you the change works from a clean checkout.

Suppose you ask Codex to add a dependency to a project. It reports that the app now runs and shows a passing test. A teammate opens the same commit in a fresh Dev Container and gets a missing module error. What evidence would have caught this before the change was merged?

## Review the change

1. **State the expected behavior.** A teammate starting from a clean checkout should be able to run the app using the documented setup steps.
2. **Read the diff.** Check the dependency manifest, lockfile, and container setup. If the agent installed a package only in its running environment, what will install it for your teammate? Look for unrelated changes, exposed credentials, and tests that were weakened to pass.
3. **Verify independently.** Rebuild the container from the committed files, run the app, and run the tests yourself. Check that the tests exercise the code that imports the new dependency.
4. **Give actionable feedback.** Identify the failure, explain its impact, and describe how to verify the fix. Review the revised diff and repeat the check.

A useful review comment might read, “The app fails to import `requests` in a fresh container. Please declare the dependency in the project manifest, update the lockfile, and confirm the app starts after a rebuild.”

Apply the same checks to a teammate’s patch or your own. Before approving, be ready to explain what changed, what you verified, and what remains uncertain.
