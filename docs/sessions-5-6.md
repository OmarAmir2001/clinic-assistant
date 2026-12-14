# Sessions 5–6 in one evening (3 hours)

This branch is the end state of the condensed session that covers Session 5 (data and containers) and Session 6 (safe booking) together. The code is the same as `session-6`; only this note is new.

- **Start from:** `session-4`
- **End state:** this branch (`session-5-6`), the same code as `session-6`
- **Presenter:** `S5-6-Applied-Presenter.html` (25 slides). The step numbers on the slides ("S5 · Step 9", "S6 · Step 8") match the original Session 5 and 6 scripts.

## Before the session (homework)

```bash
git switch session-4
docker run --rm hello-world
docker pull pgvector/pgvector:pg17
```

## What we do live

| Part | Problem | Fix | Prove it |
|---|---|---|---|
| 1 | Restart, and the booking is gone | `app/db/models.py`, SQLAlchemy, `app/db/setup.py` | the booking survives a restart |
| 1 | It works on my machine | `compose.yaml`: PostgreSQL in Docker, one line in `.env` | `python -m app.db.break_it`; `down` vs `down -v` |
| 2 | Two patients, one slot | `SlotRepository.lock()`: `SELECT ... FOR UPDATE` | `python -m labs.rush`: 1×201, 19×409 |
| 2 | The answer got lost | the `Idempotency-Key` header | `python -m labs.retry` |
| 2 | A change in two steps | one transaction per change | `python -m labs.crash` |
| — | Every promise | | `python -m labs.check_all`: 17 of 17 |

## Shown, not typed

The SQL-by-hand and SQLite examples, the API in a container (`Dockerfile`), fingerprints for uploaded files.

## Assignment

1. Checkpoint 1: trace `POST /appointments`; find the bug on the `checkpoint-1` branch; one decision record.
2. RFC: AD-2 Storage.
3. A `patients` table design.
4. Run the API in a container: `docker compose up -d --build`.
5. Drop the lock and turn the database's refusal into a 409. What still works, what breaks?
