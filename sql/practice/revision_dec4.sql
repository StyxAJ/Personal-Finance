--list the categories that have zero transactions, and explain why the query needs a LEFT JOIN.
SELECT c.id,c.name from categories c
LEFT JOIN transactions t ON c.id = t.category_id
    Where t.category_id is null;

-- LEFT JOIN keeps every category, even ones with no matching transaction; those get NULL in
-- all t columns, so "t.category_id IS NULL" picks them out. An INNER JOIN would drop them, so this would always return 0 rows.

-- S11: safe DELETE, Transport (category_id = 8), July 2026

-- 1. Look first: confirm exactly which rows will go (expect 11)
SELECT * FROM transactions
WHERE category_id = 8
  AND txn_date >= '2026-07-01' AND txn_date < '2026-08-01';

-- 2. Open a transaction so nothing is permanent yet
BEGIN;

-- 3. Delete, using the SAME WHERE copied from step 1 (expect DELETE 11)
DELETE FROM transactions
WHERE category_id = 8
  AND txn_date >= '2026-07-01' AND txn_date < '2026-08-01';

-- 4. Verify: rerun step 1's SELECT (expect 0 rows)

-- 5. Undo, because this is practice (in real use: COMMIT only if 3 and 4 matched)
ROLLBACK;
