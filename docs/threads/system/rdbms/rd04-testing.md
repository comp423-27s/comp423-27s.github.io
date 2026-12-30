---
code: RD23
title: "Testing with Databases"
type: reading
threads: ["System / RDBMS", "SDE / Testing"]
authors: ["Kris Jordan"]
date: 2027-03-04
due: 2027-03-05
---

# Testing with Databases

??? note "Why you're reading this"
    A test that reads the object it just changed can pass even if another request would never see the update. TK07 needs evidence from persisted state.

[Open the SQLAlchemy 2.0 reading](https://docs.sqlalchemy.org/en/20/orm/session_transaction.html)

Read the section on **joining a session into an external transaction for a test suite**. Compare that isolation pattern with the [CSXL service fixtures](https://github.com/unc-csxl/csxl.unc.edu/blob/c71f4488ef5a220c7a141c9f34871a4ab5bf0881/backend/test/services/fixtures.py). Use a disposable test database with synthetic identities, separate from your development data.

Design a fixture that starts each test with known rows and cleans up after failure. For an ordinary service test, decide whether a rollback fixture is sufficient. For a committed visibility or concurrency check, use independent connections and transactions. A shared outer transaction cannot demonstrate visibility to another connection.

For each case, record the HTTP outcome and the rows observed from a fresh session. Include a denied operation, a successful insert and a duplicate alias. Run tests in a different order to detect shared state.

## Check your understanding

How can you tell whether a green test observed a cached object, an uncommitted write or a durable change?

[Optional archived SQLModel examples](reference-rd04-testing.md)
