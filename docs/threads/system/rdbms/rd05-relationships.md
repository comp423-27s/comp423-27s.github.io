---
code: RD24
title: "Entity Relationships in SQLAlchemy"
type: reading
threads: ["System / RDBMS"]
authors: [Kris Jordan]
date: 2027-03-01
due: 2027-03-16
---

# Entity Relationships in SQLAlchemy

??? note "Why you're reading this"
    You will model link ownership in TK07 and review relationships in your team’s CSXL schema. The relationship affects deletion, access rules and the cost of listing records.

[Open the SQLAlchemy 2.0 reading](https://docs.sqlalchemy.org/en/20/orm/basic_relationships.html)

For March 1, inspect **One To Many** with the instructor. By March 16, also read **Many To One** and the association table example under **Many To Many**.

Compare a link with a single owner to the [event registration entity](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/backend/entities/event_registration_entity.py), which connects users and events. Draw the keys, cardinality and a foreign key constraint for each. Distinguish a mapped attribute such as `user_id` from a Python relationship attribute such as `user`.

Sketch a query that retrieves a user’s links. Predict when following a relationship may issue additional queries. Decide what should happen on deletion and whether your decision is enforced in the database, ORM or service.

## Check your understanding

Does preventing duplicate registrations also prevent two students from claiming the last seat? Explain the difference.

[Optional archived SQLModel examples](reference-rd05-relationships.md)
