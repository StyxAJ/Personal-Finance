# api/practice — learning files, not part of the app

| File | What it is | Run it |
|---|---|---|
| `fastapi_practice.py` | FastAPI practice routes (`/hello/{name}`, `/students/{id}`, `/accounts/{id}`) from the freeCodeCamp course | `python -m uvicorn api.practice.fastapi_practice:app --reload` (from the repo root) |
| `db_check.py` | First psycopg test: connect to `finance` and print 5 rows | `python api/practice/db_check.py` |

Both need `DB_PASSWORD` set in the same terminal: `read -s DB_PASSWORD` → `export DB_PASSWORD`.

The real app lives in [`api/main.py`](../main.py).
