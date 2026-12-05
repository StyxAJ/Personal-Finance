# ADR-001 : payment_method

Problem: Each transaction needs a payment method (cash, debit or credit), and the database must not accept anything else
Option | Good | Bad
A: Log manually (payment_method text) | easy, no setup | 'Cash ', 'card' and 'bitcoin' are all accepted
B: CHECK list (CHECK (payment_method IN ('cash','debit','credit'))) | you write the 3 allowed values; Help keeping the data record based on known factors | if any old expense used new record then updating is an issue
C: its own table payment_methods + a foreign key | we have a list of payment list that we can refer | more tables to store and note and possible error when join
Decision: I chose B and C because we are working with know variables and known what to assign

Contract: ALTER TABLE transaction ADD ROW <new details>

# Compare it with this one and see what's different.:

# ADR-001: How to store payment_method

- **Date:** 2026-12-05
- **Status:** proposed

## Problem

Each transaction needs a payment method (cash, debit or credit), and the database must not accept anything else.

## Options

| Option                     | Good                                           | Bad                                                             |
| -------------------------- | ---------------------------------------------- | --------------------------------------------------------------- |
| A: free text column        | easy, no setup                                 | 'Cash ', 'card' and 'bitcoin' are all accepted                  |
| B: CHECK list              | rejects anything outside cash / debit / credit | adding a 4th method means dropping and re-adding the constraint |
| C: own table + foreign key | one place to add or rename a method            | extra table and a JOIN in every query                           |

## Decision

B. There are only 3 fixed values, so a CHECK list is enough and needs no extra table. If the list starts changing often, I move to C (boring first).

## Contract

- Database change:
  `ALTER TABLE transactions ADD COLUMN payment_method text CHECK (payment_method IN ('cash','debit','credit'));`
  The 600 existing rows get NULL (unknown). A CHECK lets NULL through, so nothing breaks. I won't invent values for old rows.
- API shape: `POST /transactions/check` body gets an optional `"payment_method": "cash"`. A value outside the list → error (422 later, when Pydantic validates it).

## Request trace

client → DNS → HTTP(S) → uvicorn → FastAPI route → my function → psycopg → PostgreSQL → rows → JSON → client
Touched by this change: **FastAPI route** (new field) and **PostgreSQL** (the CHECK).

## Security check

- Secrets: none.
- Input validation: the database rejects bad values for every source (API, CSV, future scanner). The values go in with `%s` placeholders, never f-strings.
- Who can call it: same as the other endpoints.

## How I'll know it works

Test in psql:
BEGIN;
ALTER TABLE transactions ADD COLUMN payment_method text CHECK (payment_method IN ('cash','debit','credit'));
INSERT INTO transactions (account_id, category_id, amount, txn_date, payment_method) VALUES (1, 5, 10, '2026-12-05', 'bitcoin');
ROLLBACK;
Expected: `ERROR: new row for relation "transactions" violates check constraint "transactions_payment_method_check"`.
Row count after rollback must still be 600 and the sum 385323.67.
