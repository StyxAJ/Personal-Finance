# Architecture direction (decided 30 Nov 2026)

Copy of the plan decision saved in my Claude Project. My study roadmap (kept in a separate learning repo) tracks progress against it.

## The goal
A **system-architecture mindset and my own design philosophy**: hear a feature idea, design how it fits, direct AI to build it, read and review the code, keep it secure. Not a vibe coder. Later: MLOps / AIOps as the market moves; game dev needs system design too.

**Honest check:** this is a sharpening, not a pivot. Guard rails: typing goes down, not to zero (you can't review code you can't read); junior jobs still test coding and LeetCode, so both stay; don't change direction every time something gets hard.

## APIs, the core idea
An API is a **contract**: send this request, get that response. Google, AWS, Azure, Firebase, MCP and my FastAPI app all work the same way. With FastAPI I build the server side; with the others I call them.

**Request trace:** for every endpoint, draw the path and point at the line of code for each arrow:
type a URL → DNS finds the server → HTTP(S) request → uvicorn → FastAPI route → my function → psycopg → PostgreSQL → rows → dict → JSON → back.

## The framework: one contract, many sources
```
Bank CSV        Manual entry          Receipt photo (later, AI)
(raw.csv)       (POST /transactions)  (OCR / vision model)
     \               |                  /
      ----> TransactionIn contract <----     same shape from every source
                     |
          Validate + categorize            rules now, AI suggestion later
                     |
          PostgreSQL (single source of truth)
                     |
          API (FastAPI): auth, JSON out  --> Excel / dashboard / AI monthly insights
                     |
          Docker + compose --> Kubernetes
```
A new feature = a new box that plugs into an existing contract. AI plugs in at three points: reading receipts, suggesting categories, writing monthly insights.

## The workflow (every feature)
1. **Problem:** one sentence.
2. **Design note:** an ADR in [adr/](adr/README.md).
3. **Contract first:** DB change + API shape + request trace.
4. **Build with AI, I review:** AI drafts; I explain every line in the PR and write the tests myself.
5. **Verify and ship:** tests pass, numbers match known values, PR with what / why / risk.

My philosophy lives in [philosophy.md](philosophy.md).

## Weekly rhythm
- Monday A: an ADR for the week's main piece.
- B: LeetCode, hand-written, paper first.
- One D a week: a chapter of *Fundamentals of Software Architecture* (Richards & Ford) + one line in philosophy.md.
- Saturday: no-AI self-test with an explain/review part, plus 25 min reading → my reading notes (3 lines: problem, idea, how it applies). Order: MCP intro → Fielding ch 5 (REST) → The Twelve-Factor App → "Hidden Technical Debt in ML Systems".

## Books (one at a time)
Now: *Fundamentals of Software Architecture*. Later: *How Linux Works* (Docker weeks), *Designing Data-Intensive Applications* (after the arc).
