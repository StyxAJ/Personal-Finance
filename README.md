# Personal Finance Analytics

A personal finance tracker built as a framework. It takes transactions from CSV bank exports or manual entry (more sources later), cleans them, and stores them in PostgreSQL, where the database itself rejects bad data. An API answers questions like "What did I spend per category in March?" and "Which categories went over budget this month?". Every source feeds the same transaction format, so new features plug in without rewriting the core: today it handles personal finance, and later it could grow into simple accounting for a small business.

Sample data: one year of transactions (Oct 2025 – Sep 2026), amounts in AED.

## Highlights

- **25x faster query with one index:** on 200,000 rows, a composite index on `(category_id, txn_date)` took a category + date-range query from **30.4 ms (Parallel Seq Scan) to 1.2 ms (Bitmap Index Scan)**. Write-up: `sql/project/indexes.md`
- **The database rejects bad data on its own:** `CHECK (amount > 0)`, unique category names, foreign keys, and a `budgets` table with one budget per category per month.
- **Two tools, one answer:** 618 messy rows cleaned in Excel down to 600, and the totals match PostgreSQL exactly (**600 rows, 385,323.67 AED**).
- **Real reporting questions:** net savings per month, loss months, top 2 spending categories per month (window functions), categories over budget.

## Why I built this

Most finance trackers I tried were either cumbersome, behind a paywall, or forced one rigid structure. But money changes shape over a life: a student lives on an allowance, an adult on a salary, and later on several sources of income. I want a tool that grows with the person and keeps them in control of all their own data.

AI can help, but it shouldn't be trusted with people's money data unchecked, especially for users who are new to AI tools. So AI features here get guard rails: anything AI adds goes through the same validation as manual entry, and AI can't delete data. The project is open source so that people new to system design can explore how the pieces fit together.

## Tech

PostgreSQL 18 · Python 3 (`csv`, `random`, `datetime`) · Excel (Power Query, XLOOKUP, SUMIFS, PivotTables) · VS Code · Git/GitHub

## Data model

![ERD](docs/erd.png)

| Table          | Holds                                                      | Key rules                                                  |
| -------------- | ---------------------------------------------------------- | ---------------------------------------------------------- |
| `categories`   | id, name, type (`income` / `expense`)                      | name is unique                                             |
| `accounts`     | id, name (e.g. Main Checking, Credit Card)                 |                                                            |
| `transactions` | id, account_id, category_id, amount, txn_date, description | amount > 0; account and category must exist (foreign keys) |
| `budgets`      | id, category_id, month, limit_amount                       | limit > 0; one row per (category, month)                   |

Amounts are always positive. Whether money comes in or goes out is decided by the category's `type`, so a transaction can never have the "wrong sign".

## Project structure

| Folder / file                                 | What's in it                                                                                                                                   |
| --------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `sql/project/schema.sql`                      | Tables: `categories`, `accounts`, `transactions`                                                                                               |
| `sql/project/schema_v2.sql`                   | Constraints + the `budgets` table                                                                                                              |
| `sql/project/seed.sql`                        | The 10 categories and 2 accounts                                                                                                               |
| `sql/project/budgets.sql`                     | Monthly budgets (September 2026)                                                                                                               |
| `sql/project/monthly_totals.sql`              | Income, expense and net savings per month                                                                                                      |
| `sql/project/joins.sql` · `subqueries.sql`    | Spend per account and category; transactions above their category's average                                                                    |
| `sql/project/indexes.md`                      | The 200k-row index benchmark (plans and timings)                                                                                               |
| `data/generate_data.py`                       | Generates `clean.csv` (600 rows) and a deliberately messy `raw.csv`                                                                            |
| `data/make_big.py`                            | Generates `big.csv` (200,000 rows, not committed) for the index benchmark                                                                      |
| `api/main.py`                                 | The FastAPI app: `/health`, `/categories/{id}`, `POST /transactions/check`                                                                       |
| `docs/`                                       | ERD, architecture direction, design philosophy, ADRs                                                                                            |
| `excel/finance_analysis.xlsx`                 | Cleaning, lookups, SUMIFS analysis and PivotTables                                                                                             |

## How to run

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
psql -d finance -f sql/project/schema.sql
psql -d finance -f sql/project/schema_v2.sql
psql -d finance -f sql/project/seed.sql
psql -d finance -f sql/project/budgets.sql
python data/generate_data.py
psql -d finance
\copy transactions(account_id, category_id, amount, txn_date, description) FROM 'data/clean.csv' CSV HEADER
```

Check: `SELECT count(*), sum(amount) FROM transactions;` returns **600 | 385323.67**.

For the index benchmark: `python data/make_big.py`, then follow `sql/project/indexes.md`.

To back up the database (from WSL or any bash shell): `./backup.sh` writes a dated `pg_dump` file. Dumps are gitignored.

## Use it for your own finances

1. Create the database and run the two schema files.
2. Edit `seed.sql` with your own categories (each marked `income` or `expense`) and accounts.
3. Export your bank statement as CSV and shape it into five columns: `account_id, category_id, amount, txn_date, description`. Amounts positive, dates as `YYYY-MM-DD`. If the export is messy, the Excel cleaning steps in `finance_analysis.xlsx` show how to fix it.
4. Load it with the `\copy` line above.
5. Replace the rows in `budgets.sql` with your own monthly limits, then run the reports in `sql/project/`.

## Roadmap

Goal and design workflow: [docs/architecture-direction.md](docs/architecture-direction.md).

- [x] SQL: schema, constraints, reports, window functions, index benchmark
- [x] Excel: cleaning, lookups, SUMIFS, PivotTables
- [x] Excel dashboard: 2 charts + a slicer (auto-refresh from new files: not yet)
- [ ] REST API over the database (FastAPI) with tests — in progress: `/health`, `/categories/{id}`, request validation
- [ ] Architecture docs: diagram, design decisions (ADRs), design philosophy
- [ ] Docker and Docker Compose (API + database)
- [ ] Kubernetes deployment
- [ ] First framework extension: receipt scanning (AI)

