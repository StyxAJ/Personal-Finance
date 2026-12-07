# ADR-003: Docker API and DB

- **Date:** 2026-12-07
- **Status:** proposed

## Problem

Run the API and the database as containers, so the app starts the same way on any machine.

## Options

| Option | Good | Bad |
| ------ | ---- | --- |
| A  API container and Postgres container | The whole app starts the same way on any machine with nothing installed | Data inside a container is lost when it's removed (like bold_dewdney) unless I give it a volume; my 600 rows have to be loaded into it; extra learning curve |
| B  API in a container, Postgres stays installed on Windows | Data stays local; uses fewer resources; simple API image | On a new machine I'd have to install Postgres myself; remote access needs extra network setup |

## Decision

I chose A because the goal is for the app to start the same way on any machine, and B would still need Postgres installed by hand on each one.

## Contract

- Infrastructure change: a Postgres container from image `postgres:<version I used>`, with a volume `<my volume name>` mounted at `<data path>` so the rows survive the container being removed.
- Config (names only, no values): `<the env vars my code reads>`
- API shape: unchanged.


## Request trace

client → DNS → HTTP(S) → uvicorn → FastAPI route → my function → psycopg → PostgreSQL → rows → JSON → client
(mark which arrows this change touches)

## Security check

- Secrets? Input validation? Who can call it?

## How I'll know it works

Tests I write myself + the check values.
