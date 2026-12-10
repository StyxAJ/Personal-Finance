# ADR-003: Docker API and DB

- **Date:** 2026-12-07
- **Status:** accepted

## Problem

Run the API and the database as containers, so the app starts the same way on any machine.

## Options

| Option                                                    | Good                                                                    | Bad                                                                                                                                                          |
| --------------------------------------------------------- | ----------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A API container and Postgres container                    | The whole app starts the same way on any machine with nothing installed | Data inside a container is lost when it's removed (like bold_dewdney) unless I give it a volume; my 600 rows have to be loaded into it; extra learning curve |
| B API in a container, Postgres stays installed on Windows | Data stays local; uses fewer resources; simple API image                | On a new machine I'd have to install Postgres myself; remote access needs extra network setup                                                                |

## Decision

I chose A because the goal is for the app to start the same way on any machine, and B would still need Postgres installed by hand on each one.

## Contract

- Infrastructure change: a Postgres container from image `postgres:18`, with a named volume `pgdata` mounted at `/var/lib/postgresql`, so the rows survive the container being removed. Port 5433 on the laptop goes to 5432 inside the container.
- Config (names only, no values): API: DB_HOST, DB_NAME, DB_USER, DB_PASSWORD. Container: POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB.
- API shape: unchanged.

## Security check

- The password comes from an environment variable, never from a file or the image.
- Publish the port on this laptop only: `-p 127.0.0.1:5433:5432` (plain `-p 5433:5432` also listens for other devices on your network).

## How I'll know it works

`docker rm -f finance-db`, run it again with the same volume, and `SELECT * FROM accounts;` still shows Main Checking. (Done on Mon 7 Dec ✓)
