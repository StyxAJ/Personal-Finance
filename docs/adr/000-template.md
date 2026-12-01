# ADR-000: <decision in a few words>

- **Date:** YYYY-MM-DD
- **Status:** proposed / accepted / replaced by ADR-00N

## Problem
One sentence: what does the user need?

## Options
| Option | Good | Bad |
|---|---|---|
| A |  |  |
| B |  |  |

## Decision
Which option, and the one main reason.

## Contract
- Database change:
- API shape (request → response):

## Request trace
client → DNS → HTTP(S) → uvicorn → FastAPI route → my function → psycopg → PostgreSQL → rows → JSON → client
(mark which arrows this change touches)

## Security check
- Secrets? Input validation? Who can call it?

## How I'll know it works
Tests I write myself + the check values.
