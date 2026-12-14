# Sessions 7–10 in one evening (4 hours)

This branch is the end state of the condensed session that covers Session 7 (hybrid search), Session 8 (grounded answers), Session 9 (the agent) and Session 10 (the chat page) together. The code is the same as `session-10`; only this note is new.

- **Start from:** `session-6` (or `session-5-6`)
- **End state:** this branch (`session-7-10`), the same code as `session-10`
- **Presenter:** `S7-10-Applied-Presenter.html` (34 slides). The step numbers on the slides match the original Session 7–10 scripts.

## Before the session (homework)

```bash
git switch session-6
uv sync
uv run python -m labs.download_models   # the embedding model and the reranker, once
# and a working Gemini key in .env
```

## What we do live

| Part | Problem | Fix | Prove it |
|---|---|---|---|
| Search | LIKE compares letters | embeddings in pgvector | `labs.search_eval`: 47% → 68% |
| Search | exact codes slip | keywords + Reciprocal Rank Fusion | top 5 goes up |
| Search | order, and "nothing" | a reranker and a measured threshold | 82% first; `labs.threshold` |
| Answers | /chat never asks search | numbered evidence and strict rules | `POST /answer` |
| Answers | no evidence, still an answer | "I don't know" with no model call | |
| Answers | free text can't be checked | structured outputs, checked citations | `[7]` dropped and logged |
| Agent | it said "booked" | tools: the model asks, our code acts | `labs.chat` |
| Agent | it never stops / it forgets | a loop with a fuse; memory in PostgreSQL | |
| Agent | it books without asking | read freely; change after a yes | one yes books once |
| Chat page | twenty seconds of nothing | Server-Sent Events | `labs.stream` |
| Chat page | nobody uses a terminal | `ui/app.py` (Streamlit) | a booking from the page |
| Chat page | an answer is wrong | read the trace from the top | `labs.trace` (the Visa example) |

## Shown, not typed

JSON in words, temperature, timeouts and the silent model, the stubborn model, the SSE client (`ui/client.py`), the error messages on the page.

## Assignment

1. 10 new real questions (5 in Egyptian Arabic, 2 unanswerable); run the search labs again.
2. A prompt v3 for "not mentioned"; measure with `labs.answer_check`.
3. A `clinic_hours` tool: change only the description until the model picks it.
4. Fix the Visa failure; then find the layer of the doctor-in-Chinese and the 17:00-to-20:00 failures.
5. Capstone 1 (see `docs/capstone-1.md`), and RFC AD-5 + AD-6.
