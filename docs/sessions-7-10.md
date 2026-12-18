# Sessions 7–10 in one evening (3 hours)

This branch is the end state of the condensed session that covers Session 7 (hybrid search), Session 8 (grounded answers), Session 9 (the agent) and the evaluation work together. The code is the same as `session-10`; only this note is new.

Tonight there is **no coding along**. Each idea is explained first, then the few lines of this repo that do it. Every slide names the file it shows, so you can read the code yourself afterwards.

- **Read along on:** this branch (`session-7-10`)
- **Slides:** `S7-10-Professor-Intro` (6 slides, 15 min) and `S7-10-Applied-Presenter.html` (41 slides)

## The evening

| Time | Part | Who | What |
|---|---|---|---|
| 15 min | Introduction | the professor | where we are after Session 6, the system on one page, the plan |
| 48 min | Part 1 · Find | Omar | `LIKE` → embeddings in pgvector → words + meaning, fused → a reranker and a "nothing found" line |
| 10 min | Break | | |
| 45 min | Part 2 · Answer, then act | Mohamed | RAG, structured output, tool calling, the agent loop, memory, a yes before any change |
| 10 min | Break | | |
| 52 min | Part 3 · Measure | Ahmed | golden sets, hit@1 / hit@5 / MRR, the threshold, code checks, the agent's path, reading a trace; wrap-up and assignment |

Each part ends with a short checkpoint (A, B or C) and a "where to go next" slide with what we did not cover.

## Part 1 · Find (Omar)

| Step | Idea | Where in the repo | First right chunk |
|---|---|---|---|
| Letters | SQL `LIKE` | | 47% |
| Meaning | E5 embeddings (384 numbers), HNSW index, cosine distance | `app/providers/embeddings/e5.py`, `app/repositories/chunks.py` | 68% |
| Words | full-text search: `tsvector`, `@@`, a GIN index | `app/db/models.py`, `app/repositories/chunks.py` | |
| Fusion | Reciprocal Rank Fusion, `1 / (60 + rank)` | `app/services/search.py` | 66% (84% in the top 5) |
| Reranker | a cross-encoder reads question and chunk together, on the 10 fused candidates | `app/providers/rerankers/cross_encoder.py`, `app/services/search.py` | 82% |
| A line | below 0.05 the search says "nothing found" | `RERANK_THRESHOLD` in `app/core/config.py` | |

## Part 2 · Answer, then act (Mohamed)

| Idea | Where in the repo |
|---|---|
| RAG: numbered evidence, strict rules, "I don't know" with no model call | `app/services/answer.py`, `app/prompts/answer/v2/` |
| Structured output: a form the model fills; citations checked by code | `ModelAnswer`, `checked_sources()` in `app/services/answer.py` |
| Tools: a Pydantic form per tool; one door that checks every call | `app/services/tools.py` |
| The loop with two fuses: 5 model calls, 20,000 tokens | `app/services/agent.py`, `AGENT_MAX_STEPS`, `AGENT_TOKEN_BUDGET` |
| Memory: every message saved in PostgreSQL; the last 30 sent back | `AGENT_HISTORY_MESSAGES` |
| Human in the loop: a write waits for the patient's yes, then runs once | `writes=True` tools in `app/services/tools.py` |

## Part 3 · Measure (Ahmed)

| Component | Exam | Run it |
|---|---|---|
| search | `data/search_questions.json`: 38 questions, 6 with no answer | `uv run python -m labs.search_eval --misses` |
| the line | the reranker's scores, answerable vs not | `uv run python -m labs.threshold` |
| answers | 14 questions, 6 must say "I don't know" (11 / 14 pass) | `uv run python -m labs.answer_check` |
| agent | 4 messages, 7 checks on the path, the yes and the database | `uv run python -m labs.booking_flow` |
| a failure | the conversation line by line; the first wrong line names the layer | `uv run python -m labs.trace` |

## Run the labs yourself

```bash
git switch session-7-10
uv sync
uv run python -m labs.download_models   # the embedding model and the reranker, once
docker compose up -d db
uv run python -m app.db.setup
uv run fastapi dev                      # terminal 1, keep it open
uv run python -m labs.upload_docs       # terminal 2: the 7 clinic documents
```

You need a working Gemini key in `.env` for the answer and agent labs.

## Not covered tonight

Session 10's chat page (streaming with Server-Sent Events and `ui/app.py`) is in the code on this branch but is not presented. Run it with `uv run python -m streamlit run ui/app.py` while the API is running (http://localhost:8501).

## Assignment

1. 10 new real questions (5 in Egyptian Arabic, 2 unanswerable); rerun the search exam.
2. A prompt v3 for "not mentioned"; measure it with `labs.answer_check`.
3. A `clinic_hours` tool: change only its description until the model picks it.
4. Fix the Visa failure; then find the layer of the doctor-in-Chinese and the 17:00-to-20:00 failures in the trace.
5. Capstone 1 (see `docs/capstone-1.md`), and RFC AD-5 + AD-6.
