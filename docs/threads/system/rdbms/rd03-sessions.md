---
code: RD22
title: "Engines, Sessions, and Transactions in SQLAlchemy"
type: reading
threads: ["System / RDBMS"]
authors: [Kris Jordan]
date: 2027-03-01
due: 2027-03-04
---

# Engines, Sessions, and Transactions in SQLAlchemy

??? note "Why you're reading this"
    The TK07 service must handle a failed write without losing the winning link or leaving a broken session behind.

[Open the SQLAlchemy 2.0 reading](https://docs.sqlalchemy.org/en/20/orm/session_basics.html)

Read **What does the Session do?** and the basics of opening, committing, rolling back and closing a session. Compare the examples with [CSXL’s database module](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/backend/database.py).

Trace the lifetime of the engine, a request-scoped session and one transaction. Locate where CSXL closes the session. Identify where your service decides the operation succeeded or failed.

Sketch two sessions trying to insert the same alias with different destinations. Annotate the unique constraint, the point a flush can fail and the rollback the losing operation needs. Distinguish an alias conflict from an unrelated database failure.

## Check your understanding

How would you demonstrate that the losing request left the winner unchanged and that its session can perform another operation?

[Optional archived SQLModel examples](reference-rd03-sessions.md)
