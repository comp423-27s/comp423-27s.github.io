---
code: LS14
title: "API Integration Testing and Authorization with Dependency Injection"
date: 2027-02-22
type: lesson
threads: ["System / Backend", "SDE / Testing"]
authors: [Kris Jordan]
links:
    - Private slides: https://docs.google.com/presentation/d/1PKNvCI5bibpwasrgi96e6hG2T40X_p2IZTQNX55rlyk/edit
    - 2026 slides: https://docs.google.com/presentation/d/1He7Al-KNOQoxo4B1cJ-rbFAfeLTn7sJsNhMVM40KPBk/edit?usp=sharing
---

## In class (50 minutes)

- 20 min — Continue [TK06 implementation](../tasks/tk06_api_implementation_p2.md) in pairs. Verify a successful request and a failure case.
- 20 min — Use the local lab below. Override only the caller identity. Test a denied cancellation and a successful one. Explain which layer enforces ownership.
- 10 min — Return to TK06 and run an end-to-end check with two demo users. Verify the private list and public redirect without lab overrides. Explain what the additional evidence establishes.

## A denied request must leave the registration intact

Work in a scratch test file in your FastAPI test environment. This simplified policy allows only the owner to cancel. It is independent of the course short-link routes. Keep it out of your TK06 submission.

Save as `test_registration.py`. Complete the two assertions before running `python -m pytest test_registration.py`. Use the response and the stored state as separate pieces of evidence.

```python
from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient


def current_user() -> str:
    raise HTTPException(status_code=401)


def cancel(registrations: dict[int, str], key: int, caller: str) -> None:
    if registrations[key] != caller:
        raise HTTPException(status_code=403)
    del registrations[key]


def test_cancel_registration():
    app = FastAPI()
    registrations = {7: "owner"}

    @app.delete("/registrations/{key}")
    def remove(key: int, caller: str = Depends(current_user)) -> None:
        cancel(registrations, key, caller)

    with TestClient(app) as client:
        app.dependency_overrides[current_user] = lambda: "other"
        response = client.delete("/registrations/7")
        raise NotImplementedError("Replace with assertions for status and stored state")

        app.dependency_overrides[current_user] = lambda: "owner"
        assert client.delete("/registrations/7").status_code == 200
        assert registrations == {}
```

Check your test by temporarily adding a deletion inside the denial branch before the exception in the scratch example. Which assertion catches the unwanted change? Remove the extra deletion and rerun.
