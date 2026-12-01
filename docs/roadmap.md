# Roadmap: Winter Arc (6 Oct 2026 – 2 Jan 2027)

Updated **Tue 1 Dec 2026**. The National Day holiday shifted everything after Week 8 by one week; the Week 13 buffer absorbed it, so the arc now ends **Sat 2 Jan**.
Goal and workflow: [architecture-direction.md](architecture-direction.md).

## Where I am

**7 of 12 weeks done, Week 8 about half done.** In numbers: 24 LeetCode problems + 3 sorting algorithms, 23 SQL practice files, a 4-table schema with constraints, a 25x index speed-up, an Excel model that matches SQL to the fils, 10 theory notes, 108 log entries, 38 merged pull requests.

| Week | Dates | Main skill | Status | Proof in the repo |
|---|---|---|---|---|
| 1 | 6–10 Oct | SQL basics, schema | Done | `sql/project/schema.sql` |
| 2 | 12–17 Oct | SQL on my own data, generator | Done | `data/generate_data.py`, `monthly_totals.sql` |
| 3 | 19–24 Oct | JOINs, subqueries, CTEs | Done | `joins.sql`, `subqueries.sql` |
| 4 | 26–31 Oct | Constraints, indexes, window functions | Done | `schema_v2.sql`, `indexes.md` (30.4 → 1.2 ms) |
| 5 | 2–7 Nov | Excel cleaning + lookups | Done | `excel/finance_analysis.xlsx` |
| 6 | 9–14 Nov | PivotTables + dashboard | Done (refresh-from-new-data cut) | Dashboard sheet |
| 7 | 16–21 Nov | Linux + Git | Done (self-test stopped at task 2) | `backup.sh`, `notes/linux.md` |
| **8** | **23 Nov – 5 Dec** | **API by hand + architecture start** | **In progress (~50%)** | `api/main.py` |
| 9 | 7–12 Dec | Docker: API and DB in their own containers | Next | |
| 10 | 14–19 Dec | Docker Compose: one command runs everything | Next | |
| 11 | 21–26 Dec | Kubernetes basics | Next | |
| 12 | 28 Dec – 2 Jan | Whole app on Kubernetes, portfolio wrap-up | Next | |

## Week 8 checklist (holiday mode until Sat 5 Dec)

**Architecture track (new)**
- [ ] README "What this is" paragraph + `docs/architecture.png` (my own drawing)
- [ ] Request trace for `GET /categories/5`, starting at DNS
- [ ] `docs/philosophy.md`: my own words
- [ ] ADR-001: `payment_method` (free text vs CHECK list vs own table)

**API**
- [x] psycopg connection, password from an env var
- [x] `GET /health`
- [x] `TransactionIn` model + `POST /transactions/check` (validation only: 200 / 422)
- [x] `GET /categories/{id}` with a 404
- [ ] `GET /transactions?month=`
- [ ] `POST /transactions` (real insert; category must exist; amount > 0)
- [ ] Roll back a failed insert
- [ ] `PUT` + `DELETE /transactions/{id}`
- [ ] pytest: `/health` + 3 tests (there are **0 tests** today)
- [ ] README "API" section
- [ ] Self-test: `GET /budgets/overspend?month=` + one passing test, 60 min, no AI (Sat 5 Dec, else Sat 12 Dec)

**DSA**
- [x] Insertion sort, merge sort, quicksort, LC 56
- [ ] LC 88
- [ ] Blank redos: merge sort, quicksort

## Design review notes (from reading the code on 1 Dec)
Good material for ADRs and review practice, **not** to fix all at once:
1. Every endpoint opens its own database connection with the same settings copied in. → One `get_connection()` helper (or a FastAPI dependency) so the settings live in one place.
2. The password comes from an env var, but `dbname` and `user` are hard-coded. → Week 9 (Docker) will need `DB_NAME`, `DB_USER`, `DB_HOST` as env vars too (Twelve-Factor "config in the environment").
3. `amount > 0` is only checked by the database, so a bad amount becomes a 500 instead of a clean 422. → Validate it in `TransactionIn` too (fail early, explain clearly).
4. No tests yet. → Tests are my spec in the new workflow; start with `/health`.
5. `GET /` still returns "Hello World". → Remove, or make it point to `/docs`.

## Carried over (after the arc, or when a slot frees up)
LC 303, 121 redo, 232, 682, 3, 876, 74 one-list, 141 slow/fast · Bandit 6–8 · SQL running totals/LAG + final SQL self-test · Shell vs SQL · backup.sh keep-last-7 · Power Query refresh · `GET /summary/monthly`.
**Theory review:** OS 1 processes, OS 2 scheduling, isolation levels, DBMS review + rewrite `dbms-05-indexes.md`, OOP quiz, memory hands-on.
**Parking lot:** receipt scanning (first framework extension), MLOps / AIOps path, *Designing Data-Intensive Applications*, web dev side income, RAM upgrade.
