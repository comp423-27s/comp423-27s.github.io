---
code: RD21
title: "Querying with SQLAlchemy"
type: reading
threads: ["System / RDBMS"]
authors: [Kris Jordan]
date: 2027-02-26
due: 2027-03-02
---

# Querying with SQLAlchemy

??? note "Why you're reading this"
    In TK07 you need to show a student only their own links. The difference between filtering in SQL and filtering after loading every row matters for both correctness and efficiency.

[Open the SQLAlchemy 2.0 reading](https://docs.sqlalchemy.org/en/20/orm/quickstart.html)

Read **Declare Models** and the sections on SELECT and UPDATE in the guide. Use the CSXL checkout from [RD27](../../teamwork/rd_code.md). No banking demo is required.

Compare the [event registration mapping](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/backend/entities/event_registration_entity.py) with a raw SQL query from RD20. Trace each step in the following example.

~~~python
from sqlalchemy import select
from backend.entities.event_registration_entity import EventRegistrationEntity

def registrations_for(session, user_id):
    statement = select(EventRegistrationEntity).where(
        EventRegistrationEntity.user_id == user_id
    )
    return session.scalars(statement).all()
~~~

Distinguish building the statement from executing it. Predict the result for a user with no registrations. Identify the equivalent filter for a short link and explain where the trusted user ID comes from.

## Check your understanding

If two students choose the same alias, can a SELECT alone guarantee a single winner? Explain which database rule you need.

[Optional archived SQLModel examples](reference-rd02-querying.md)
