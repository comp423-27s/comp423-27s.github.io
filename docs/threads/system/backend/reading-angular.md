---
code: RD27A
title: "Reading an Existing Angular Application (outline)"
date: 2027-03-05
due: 2027-03-16
type: reading
threads: ["System / Backend", "SDE / Debugging", "SDE / Code Review"]
---

# Reading an Existing Angular Application

??? note "Why you're reading this"
    In the maintenance lab, you’ll change how remaining seats appear. How would you tell whether an incorrect count came from the API or the Angular template?

!!! note "Spring 2027 outline"
    The reading is in development. The sources below are optional while the outline is under review.

Use the [March 15 setup](../../teamwork/rd_code.md) to prepare for the [March 17 maintenance lab](../../../lessons/2027_03_17_relationships.md). Start after spring break.

## Proposed sections

1. Find the [event detail template](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/frontend/src/app/event/event-details/event-details.component.html) and identify the state behind the displayed seat count.
2. Trace a template binding to a component and an injected service.
3. Match the asynchronous response to the loading, success, empty and failure states.
4. Review a small generated change and repeat the browser check with contrasting demo data.

## Practice question

The API returns nine registrations for ten seats, but the page says the event is full. Where would you look first, and what would you compare?

## Suggested sources

- [Angular, Anatomy of components](https://angular.dev/guide/components) — Find the TypeScript class, template and selector.
- [Angular, Injecting a dependency](https://angular.dev/tutorials/learn-angular/20-inject-based-di) — Follow the service value into the template and compare it with the event display.
