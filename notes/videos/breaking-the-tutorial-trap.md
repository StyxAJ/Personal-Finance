# Breaking the tutorial trap — how to build projects above your level

- **Video:** "Breaking the tutorial trap" (Coding Gopher, YouTube) — https://www.youtube.com/watch?v=K7YIZxdN1NM
- **Watched:** 3 Dec 2026 · notes summarised from the transcript
- **Skip:** the TryHackMe sponsor segment and the course/mock-interview ads at the end.

## TL;DR
People who build "impossible" projects (Shazam clone, BitTorrent client, falling-sand physics) weren't ready either. They follow a repeatable loop:
1. **Ugly heartbeat first:** get one thin path working from input to output in the first sitting.
2. **Primary sources when tutorials run out:** specs, RFCs, manuals, original papers — with the **closed-tab rule**.
3. **Isolate every unknown** in a tiny scratch file, never inside the broken main project.
4. **Pick deep, narrow projects**, not wide generic clones.
5. **Build by hand first; bring AI back later** — then you can see through the whole stack.

## 1. The trap
- Two loops keep people stuck: rebuilding safe clones (task tracker, weather app, CRUD wrapper), or letting an AI agent dump thousands of lines they can't debug.
- Most ambitious projects die in the **first 48 hours**, before any meaningful code: days spent on folder layout, config parsers, CLI flags and abstract interfaces for modules that don't exist yet. Lots of boilerplate, nothing that runs, momentum gone.
- Why: planning feels safe; touching the hard, unknown core feels scary.

## 2. Ugly heartbeat
- Example: Git's very first commit (Linus Torvalds, April 2005) was ~1,000 lines of rough C that hashed files, compressed them and wrote them to disk. No branches, no merge, no network — but it **worked on day one**.
- Rule: **build vertically, not horizontally.** One thin needle from input to output in the first session.
- Shazam example: hour 1 = ~30 ugly lines that read a WAV file, run a Fourier transform on one slice and print which note was played. Once it answers back, you iterate on a living thing.
- Then break it on purpose (add background noise). The failure shows you *why* the advanced technique exists — you feel the bug it solves.

## 3. Primary sources + the closed-tab rule
- Past beginner level, tutorials disappear. That's where real engineering starts, not a sign you're out of your depth.
- Tutorials feel productive, but you're copying decisions someone else made.
- Real specs are often short: the original BitTorrent spec fits on a few pages; the 2003 Shazam paper is ~7 pages; the Redis wire protocol is built on a handful of prefix characters.
- **Closed-tab rule:** read the spec or repo until the rules click → sketch the layout / state machine on paper → **close the tab** → then type. You rebuild the logic yourself, so the result is yours.

## 4. Isolate hard problems (day 3)
- Projects rarely die from one hard problem; they die when **3–4 unfamiliar problems meet on one line**. Every guess in a big messy repo breaks two other things.
- Rule: **never learn a new primitive inside a broken codebase.** Leave the project broken, open a `scratch/` folder, write a ~30-line file with only the confusing thing and a print of the raw output.
- Break it on purpose until you can **predict the output before pressing Enter**. 20 focused minutes there beat hours of blind guessing.
- Then drop the understood building block back into the project.

## 5. Choose deep projects
- Narrow enough to fit in ~1,000 lines, deep enough that another engineer asks "how did you do that?".
- Examples given: audio fingerprinter from raw WAV, falling-sand simulator, a **mini Docker runtime (~400 lines) using Linux namespaces, cgroups and pivot_root** (containers = three kernel features working together), a CRDT-based collaborative editor, a time-travel debugger.

## 6. Closing point
Finish one deep project by hand and you stop waiting to feel ready. Ironically, you then become far more effective with AI, because you understand the whole stack.

---

## What this means for me (my plan)
| Video idea | Where it already lives in my plan | Action |
|---|---|---|
| Ugly heartbeat | `GET /health` was my heartbeat; the request trace is "one thin needle" | **Keep ADRs to one page**, then build a thin end-to-end slice the same day. Design must not become the "marble floor before the tent". |
| Closed-tab rule | Wed 25 Nov: copied `/categories` from Stack Overflow and couldn't debug the 500 | Read → sketch on paper → close tab → type. Use it for every docs page. |
| Scratch isolation lab | Lamp/oil practice files (`api/practice/`, `race.py`, `deadlock.py`) | When stuck, make a 30-line scratch file and **predict the output first** (my weak spot: skipping predictions). |
| Primary sources | Saturday reading slot (MCP intro, Fielding REST, Twelve-Factor, ML debt paper) | Keep it; specs are shorter than they look. |
| Build by hand, then AI | Guard rail: typing goes down, not to zero | DSA stays hand-written; app code: AI drafts only after I've built the heartbeat myself. |
| Mini Docker runtime | Week 9–10 Docker | Parking lot: a stretch project to *really* understand containers (after the arc). |

**Honest tension:** the video warns against planning architecture before anything runs. My new direction is architecture-first. Both fit if **design stays small and immediately followed by a working slice** — design the next step, not the whole cathedral.
