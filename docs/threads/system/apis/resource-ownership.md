---
code: RD15A
title: "Authentication, Authorization, and Resource Ownership (outline)"
date: 2027-02-05
due: 2027-02-11
type: reading
threads: ["System / APIs", "System / Backend", "SDE / Testing"]
---

# Authentication, Authorization, and Resource Ownership

??? note "Why you're reading this"
    In the February 22 lab, you’ll check what happens when one student tries to cancel another’s registration. What evidence would show the server protected the record?

!!! note "Spring 2027 outline"
    The reading is in development. The sources below are optional while the outline is under review.

Prepare for [February 12](../../../lessons/2027_02_12_api_design.md) and the [February 22 authorization lab](../../../lessons/2027_02_22_testing_di.md).

## Proposed sections

1. Distinguish establishing the caller’s identity from granting access to one operation.
2. Compare roles with ownership using a student cancelling an event registration.
3. Place permission checks on the server. Apply least privilege and deny access by default.
4. Test the owner, another student and an unauthenticated caller. Check the response and the stored record.

## Practice question

A student signs in and changes the registration ID in a request. Which data can the service trust, and how would you prove a denied cancellation left the record intact?

## Suggested sources

- [OWASP, Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) — Focus on least privilege, default denial and checking permissions on every request.
- [MDN, 403 Forbidden](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403) — Compare 403 with 401 and examine the insufficient-permissions example.
