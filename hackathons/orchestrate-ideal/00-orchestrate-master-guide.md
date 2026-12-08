<div class="hero" markdown="1">

<p class="tag">ORCHESTRATE · MASTER GUIDE · DECEMBER 2026</p>

# Orchestrate: the Master Guide

What is the same in every edition: what the judges expect, how to understand a problem **yourself** first, which AI model to use for what, and how to grade your own work like a judge. Target: **top 10–50**.

<div class="stats">
<div class="stat"><b>Sat 12 Dec · 18:00</b><span>start (IST)</span></div>
<div class="stat"><b>24 h + interview</b><span>build window</span></div>
<div class="stat"><b>≈ 78 / ≈ 85</b><span>top-50 / top-10 bar</span></div>
<div class="stat"><b>55.6 → 85</b><span>October → target</span></div>
</div>
</div>

## At a glance

<div class="glance" markdown="1">
<div class="card" style="--k:var(--cyan)" markdown="1">

### 🎯 What they expect
Build an **AI agent** that solves a business problem from a dataset, in 24 hours, alone. Submit three files:

- `code.zip`: source, prompts, README (+ an `evaluation/` folder when asked)
- **output file**: one row per input row, in the exact format
- **chat transcript**: the `log.txt` that `AGENTS.md` makes every AI write

Then a **30-minute voice interview** with an AI judge.
</div>
<div class="card" style="--k:var(--amber)" markdown="1">

### 🏆 How it's scored
| Part | Points |
|---|---|
| Code zip | 30 |
| Output file | 30 |
| AI interview | 30 |
| Chat transcript | 10 |

Ties go to the **interview** first. October #1: output 28.8 · code 25.2 · interview 25.8 · transcript 8.8 = **88.6**.
</div>
<div class="card" style="--k:var(--lime)" markdown="1">

### 🧭 How to approach (every edition)
1. **Solo Hour**: understand it yourself, no AI (§4)
2. **Design**: 3 options from AI, **you** choose (§5)
3. **Scorer first**: grade against the sample file
4. **Build in small steps**, one module per prompt
5. **Review** with a second AI (Codex)
6. **Sleep**, then deliverables + 2 interview mocks
7. **Pre-submit check twice**, submit with hours to spare
</div>
<div class="card" style="--k:var(--violet)" markdown="1">

### 🤖 Models: which for what
| Job | Model |
|---|---|
| Understand, design, hard bugs | **Opus 5.5** |
| The single hardest moment | Fable 5.2 (optional) |
| Routine edits | **Sonnet 5.5** |
| Strict review, no edits | **Codex** |
| Inside the agent: bulk text | **Haiku 5.5** |
| Inside the agent: images, PDFs | **Sonnet 5.5** |
</div>
<div class="card" style="--k:var(--pink)" markdown="1">

### 🧠 Manual first
The sample answer file is the **answer key in miniature**. Before any AI:

- read the statement yourself
- open the sample **output** in Excel
- hand-trace 3 rows: *"it's X because…"*
- count every label
- write a 5-line summary + trap list

That message becomes prompt #1.
</div>
<div class="card" style="--k:var(--orange)" markdown="1">

### 📚 Which PDF when
- **00 (this one)**: read once, fully
- **01–05**: one per past edition, with its own Solo Hour, models, prompt script and self-grading. Use them as **mock contests**
- **06**: RL Gyms (a different contest)
- Contest day: this guide's §7 runbook + §9 rubric
</div>
</div>

<div class="pb"></div>

## 1. How the contest works

| | |
|---|---|
| **Format** | 24 hours, individual (*"You must work independently and submit your own work"*). Build an agent, then a 30-minute voice AI interview |
| **December 2026** | Starts **Sat 12 Dec, 18:00 IST** · submissions close **Sun 13 Dec, 18:00 IST** · interview closes **Sun 13 Dec, 19:00 IST** · results **Tue 15 Dec** |
| **AI tools** | Any are allowed (Claude Code, Codex, Cursor…). The rules don't mention personal notes; ask the organisers (§13) |
| **The repo** | A public GitHub repo with `problem_statement.md`, `AGENTS.md` (the logging rules), `dataset/` (inputs + a **sample file with answers**), a starter `code/` |
| **Submit** | 3 files, ≤ 50 MB each: code ZIP (source + README; secrets via environment variables; no venvs, build files or provided data), output file, chat log. Then start the interview before its deadline. October also asked for an **agent-trace upload** after the interview |
| **Prizes** | 1st: Claude Max + Codex Pro, 6 months each · 2nd: 3 months each · 3rd: 2 months each · 4th: Codex Pro 2 months · 5th: Codex Pro 1 month · everyone: badge, certificate, 10 AI mock-interview credits |

### The log every AI must write (`AGENTS.md`)
After **every** message you send, the AI appends an entry to `log.txt` (the path is in `AGENTS.md`: June used a shared file in your home folder, October the repo root): your prompt **word for word**, a 2–5 sentence summary, the actions, and exact `tool=` and `model=` lines. **The judge reads your prompts.** Write each one as if a judge is reading it, because one is. Never paste API keys (they'd land in the log).

**Using Codex as well?** Start it in the same folder: it reads `AGENTS.md` too and appends to the **same** `log.txt` with its own `tool=` line. June's README asked for one transcript file with each tool's section divided and labelled with the tool name. Before submitting, check that both tools' entries are in the file.

---

## 2. How it's scored, in detail
*Official sub-weights from HackerRank's "Behind the Scenes" post (first edition). Weights "can vary by edition".*

| Part | Weight | Sub-criteria | What the judges said |
|---|---|---|---|
| **Code zip** | 30 | Architecture 30 · prompt & tool craft 30 · robustness 25 · engineering rigour 15 | *"We reward only what is observable in the source code."* README claims don't count |
| **Output** | 30 | Accuracy vs a hidden answer key + a safety score | **Empty or generic justifications are capped at about 70%** |
| **Interview** | 30 | Technical depth 40 · problem understanding 25 · communication 20 · honesty 15 | **Short answers scored lower.** Probe order: pitch → architecture → safety → implementation → evaluation → monitoring → novelty |
| **Transcript** | 10 | Direction & architecture 35 · technical specificity 25 · iteration & verification 25 · safety & edge cases 15 | It grades how **you** directed the AI, not the agent |

Claude Code users were **44% of the first edition's top 50** (14% of entrants), but *"behaviour, not the tool"* made the difference.

---

## 3. What top 10–50 takes

| Part | Me, Oct | #1, Oct | **Top-50 target** | **Top-10 target** |
|---|---|---|---|---|
| Output /30 | 28.5 | 28.8 | 27 | 28 |
| Code /30 | 14.7 | 25.2 | 22 | 24 |
| Interview /30 | 8.7 | 25.8 | 21 | 24 |
| Transcript /10 | 3.7 | 8.8 | 8 | 9 |
| **Total** | **55.6** | **88.6** | **≈ 78** | **≈ 85** |

*Top-50 and top-10 bars are estimates from October's leaderboard (top 10 scored 83–89).*

**The lesson from October:** my output already matched the winners. **All 33 missing points were human parts**: how I directed the AI, how I explained the work, and how the code reads. The road to the top 50 is not a smarter algorithm; it's **me driving, verifying, and explaining**.

---

## 4. The Solo Hour: understand it yourself first (no AI)

<div class="solo" markdown="1">

### ⏱ The first 60 minutes: AI closed

| Min | Do (by hand) | Write down |
|---|---|---|
| 0–10 | Read `problem_statement.md` top to bottom, then any evaluation section | The 5 answers below |
| 10–20 | Open **every** dataset file once (Excel or VS Code): rows, columns, which ID joins to which | A file map: file → rows → key column → joins to |
| 20–40 | Open the **sample answers**. Hand-trace 3 rows: one easy, one hard, one weird | *"Row X is LABEL because…"* |
| 40–50 | Count every label (`COUNTIF` / PivotTable). Find the 3 strangest rows | The label mix; 3 weird rows |
| 50–60 | Write the 5-line summary + trap list (template below) | **This becomes prompt #1** |

**The 5 answers:** ① one input row is… ② one output row is… ③ allowed values for each label column (exact spelling) ④ how each column is graded ⑤ every deliverable besides the output.

**You're ready when you can answer, out loud:**

- How many output rows, in **which order**?
- Which columns are free text, and what must they **cite**?
- What are the 3 traps most likely to cost points?
- Where is AI **genuinely needed**, and where would plain code be exact?

**Summary template (fill in, then paste as prompt #1):**
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
</div>

### Studying the sample file in Excel
1. **Data → From Text/CSV** (never double-click the file). Set ID columns to **Text**, so `007` stays `007` and dates don't change.
2. **Never save the CSV back from Excel.** Save your work as `study.xlsx`.
3. **View → Freeze Top Row**, then **Data → Filter**. Long text: select the column → **Wrap Text**.
4. Count labels: `=COUNTIF(C:C,"notify")`; label × category: **Insert → PivotTable**; text length: `=LEN(F2)`.
5. Add a column **"my guess"**: fill it for 10 rows *before* looking at the answer. Every mismatch is hidden logic you'd have missed.

### Hold-out trick (avoid fooling yourself)
Split the sample rows: build with **two-thirds**, and keep **one-third untouched** until the end. The score on the untouched third is your honest estimate of the hidden test. If you tune on all samples, you'll overfit and the hidden score drops.

---

## 5. The approach that wins (every edition so far)

| Edition | Problem | The hard part |
|---|---|---|
| May 26 | Support triage | Answer only from given articles; know when to escalate |
| June 26 | Damage claims with photos | Reading images; photos beat the story |
| Aug 26 | WhatsApp notification router | Personalisation per user; scams always muted |
| Sep 26 | Buy or wait? | Exact 90-day cash-flow maths |
| Oct 26 | Ghost data deletion audit | Identity linking; strict step ordering |

**Every edition has the same shape:** messy input (free text, images, PDFs, voice, traps) + strict rules (policies, labels, ordering, dates) + one row per input with a justification + a sample file with answers.

> **The winning design:** *AI where interpretation is needed, plain code where proof is needed.* The LLM reads the messy parts and returns **structured JSON** with fixed labels. Python applies the rules, the maths, the ordering and the format. A validator checks every row.

**Standard module layout:** `load.py` → `understand.py` (LLM) → `rules.py` → `validate.py` → `main.py`, plus `evaluate.py` (scores against the sample), `prompts/`, `README.md`, `requirements.txt`, `.env.example`. Honest names: never `utils.py`, `final2.py`, `helper.py`.

---

## 6. Models and chats

### Three roles, three chats, one folder
| Role | Tool | Model | Edits code? |
|---|---|---|---|
| **Builder** | Claude Code | Opus 5.5 → Sonnet 5.5 for routine edits (`/model`) | ✅ the only one |
| **Reviewer** | Codex CLI, separate terminal | OpenAI's current top coding model | ❌ reads and reports |
| **Interview coach** | A **fresh** Claude Code session at the end | Opus 5.5 | ❌ |

- **One builder only:** two AIs editing the same files overwrite each other.
- **A different model family as reviewer** catches mistakes the builder is blind to.
- **All three work in the contest folder,** so all append to `log.txt`. The judge sees two tools and several models, each used for a reason: that *is* orchestration.
- **Not three chats solving the same task in parallel:** triple the tokens, three designs, a night of merging.

### Which Claude model for what
| Model | API price (in / out, per 1M tokens) | Use for | Avoid for |
|---|---|---|---|
| **Fable 5.2** | $8 / $40 | Optional: the single hardest moment (a spec you can't untangle, a stubborn bug). Uses plan limits fastest | Routine work |
| **Opus 5.5** | $4 / $20 | Understanding, the 3-design comparison, the scorer, tricky logic, the evaluation report, interview coaching | One-line edits |
| **Sonnet 5.5** | $2 / $10 | Routine edits, README, fixing a visible failing test. **Inside the agent:** images, PDFs, grounded writing | The first design decision |
| **Haiku 5.5** | $0.10 / $0.50 | **Inside the agent:** bulk, simple per-row calls (classify, extract a field, detect language) | Building the project |

**Rhythm:** Opus to understand → design → scorer → first hard module; Sonnet for the many follow-ups; back to Opus when a score drops for a reason you can't see.
**Inside the agent:** measure before choosing. *"Haiku 88%, Sonnet 92% on the held-out samples, 20× cost apart"* is exactly the sentence judges love. Claude reads text, images and PDFs; **audio must be transcribed first** with a speech-to-text model.
**Reproducibility:** current Claude models don't take sampling settings such as temperature. Pin the exact model ID and **cache every answer to disk by row ID**, so reruns give identical output at zero cost.

### Claude and OpenAI together
| Moment | Claude Code (builder) | Codex (reviewer) |
|---|---|---|
| After the 3 designs | — | "Which design breaks which rule? Don't edit files." |
| After v1 scores | — | "Audit output against the spec. Row numbers. Don't edit." |
| Before submit | Fixes only what **you** approve | Re-audits the final output, zip and README |

Rules: Codex **reads only**; **you** paste its findings to Claude and decide which to fix, with a reason (a transcript highlight). On disagreement, ask both for *the row and the rule*: the one with proof wins. Inside the agent, use **one** provider unless you can show a measured reason for two.

---

## 7. Contest-day runbook (IST)

| Time | Phase | You | AI |
|---|---|---|---|
| before 18:00 | Ready | Eat. Empty contest folder (outside `learning-log`). Both CLIs logged in. API credit loaded ($5–10, auto-reload off) | — |
| 18:00–19:00 | **Solo Hour** | §4, AI closed | — |
| 19:00–19:45 | Design | Ask for 3 designs, **choose**, write why | Proposes, warns |
| 19:45–20:15 | Scorer | Approve the metrics | Builds `evaluate.py` |
| 20:15–01:00 | Build | One module per prompt; teach-back after each; `iterations.md` | Writes, runs, scores |
| ~23:00 | Review | Paste Codex findings, accept/reject | Codex audits |
| 01:00–07:00 | 😴 **Sleep** | Non-negotiable | — |
| 07:00–11:00 | Improve + deliver | Fix the 3 worst held-out rows; 3 custom cases; README; reports from real numbers | Builds from facts |
| 11:00–12:30 | Pre-submit ×2 | §11 checklist; clean-folder run | Codex re-audit |
| 12:30–14:00 | Interview prep | 1-page cheat sheet; **2 spoken mocks** | Coach session |
| 14:00 | 🚀 Submit | 4 h buffer; quit the AI tools; build the agent trace if asked | — |
| 15:00–17:00 | 🎤 Interview | Rested, fed, cheat sheet read once | — |

---

## 8. Prompt library
1. **Kickoff:** "I've read the problem and the samples myself. My understanding: [5 lines]. Traps: [list]. Confirm or correct. Then 3 designs with trade-offs. No code yet."
2. **Decision:** "I choose B because [reason]. Build only [one module] + a test on the samples. Show me the numbers."
3. **Verify:** "Score against the held-out samples: [metrics]. Show the 3 worst rows and why."
4. **Challenge:** "You said [claim]. Show me the exact row or file that proves it."
5. **Pushback:** "No: that's dataset-specific. Make it a general rule."
6. **Review (Codex):** "Act as a strict grader. Spec + output. List every violation with row numbers. Don't edit files."
7. **Teach-back:** "Here's how I'd explain [module]: [my words]. Correct me."
8. **Deliverable:** "Write the report from these real numbers only. Mark anything uncertain."

**Avoid:** "do everything", "work on this while I'm away", "narrate it to me", "make the log look professional", off-topic tangents.

---

## 9. Evaluate yourself like a judge (the top-10 rubric)

### Code zip (30)
| Sub-criterion | Weak | Top-10 | Check |
|---|---|---|---|
| Architecture (30%) | One script does everything | Clear pipeline, one module per stage, LLM/rules boundary explicit, README diagram | Can you draw it in 30 s? |
| Prompt & tool craft (30%) | Inline prompt strings; free text parsed with regex | Prompts in files; fixed labels; JSON schema output; evidence rules; "if missing, say so" | Open each prompt: task, labels, format, evidence, missing-info rule? |
| Robustness (25%) | `try/except: pass` hides errors | Validate before/after each LLM call; one retry on bad JSON; rules fallback; flag, don't guess; cache | Feed a broken row: loud failure, safe continue? |
| Engineering rigour (15%) | Hard-coded paths, keys in code | README, `.env.example`, pinned requirements, tests, zip runs in a fresh folder | Unzip to temp, follow only the README |

### Output (30)
| Check | Top-10 bar |
|---|---|
| Accuracy | ≥ 90% field accuracy on the **held-out** samples |
| Justifications | Cite IDs, files, dates + the reason; never generic |
| Safety | Injections, scams, risky cases handled cautiously (custom cases prove it) |
| Format | Exact columns, labels, row count, **input row order** |

### Interview (30)
| Sub-criterion | Top-10 looks like |
|---|---|
| Technical depth (40%) | Names modules, libraries, why each, and the trade-off |
| Problem understanding (25%) | Restates the problem, the constraints and the traps unprompted |
| Communication (20%) | 60–90 s answers: direct answer → one concrete detail → trade-off → stop |
| Honesty (15%) | States limitations precisely; says what AI wrote and how you reviewed it |

### Transcript (10): read your `log.txt` at every phase change
| Sub-criterion | Count it |
|---|---|
| Direction (35%) | ≥ 5 *"I choose … because …"* |
| Specificity (25%) | Prompts name files, functions, schemas, labels |
| Iteration & verification (25%) | ≥ 5 *"show me the numbers / the row"*; Codex findings accepted **and** rejected with reasons |
| Safety & edge cases (15%) | ≥ 3 prompts about injection, PII, edge cases |

**Self-score sheet** (fill in before submitting):

| Part | Max | My estimate | Biggest gap → action |
|---|---|---|---|
| Output | 30 | | |
| Code | 30 | | |
| Interview | 30 | | |
| Transcript | 10 | | |

---

## 10. The interview: how to score 24+/30
**Formula (60–90 s per answer, never one-liners):** *Answer directly → one concrete detail (a file, a number, a row) → the trade-off or limitation → stop.*

**Practise these 8 out loud, twice each, recorded on the phone:**
1. The problem and your solution in one minute (problem → what you built → how → **a number**).
2. How AI is used *inside* the agent, and how you used AI *to build* it. Why doesn't the LLM decide everything?
3. Walk through one case from start to finish.
4. How you evaluated it: numbers, what failed, what you changed (`iterations.md`).
5. Where it breaks; the limitations.
6. Cost and token control (real numbers).
7. Which decisions were **yours**.
8. Production: monitoring, and what you'd add with another week.

**Rules:** it's fine to say AI wrote code ("I directed and reviewed it"). Never bluff: *"I didn't test that; I'd check it by…"* earns honesty points. **Never say "we trained the LLM"**: we *prompted* models with structured outputs.

---

## 11. Pre-submit checklist (run it twice)
- [ ] Row count = input row count; **row order = the input file's order** (compare the first 5 IDs)
- [ ] Exact column names and order; labels only from the allowed sets; JSON fields parse
- [ ] Every justification cites evidence
- [ ] Held-out sample score written in the evaluation report
- [ ] Every required report present (evaluation, usage/cost, custom cases, README)
- [ ] Zip: code + docs only, **no dataset, `.env`, keys, `.venv`, `__pycache__`**
- [ ] **Unzip into a fresh folder and run from the README** (one October entrant got 0/30 for a broken zip)
- [ ] `log.txt` has every turn with correct `tool=` and `model=`

---

## 12. Tokens and memory
**In Claude Code:** point at files (`@dataset/sample.csv`) instead of pasting them · ask for `head`, counts, one row, never whole CSVs · "edit only X; don't reprint the file" · `/compact` at about 60% (check with `/context`, spend with `/usage`) · `/clear` + a 10-line `handoff.md` between big phases · Sonnet for routine edits · plan first for big changes · paste error **text**, not screenshots.
**Inside the agent:** rules first, LLM only for ambiguous rows · cache by row ID · Haiku first, bigger model only for low-confidence rows · short fixed prompts + strict JSON · prompt caching helps only when the fixed part is long (a few thousand tokens) · the Message Batches API halves the cost of the final full run (results come back in any order: key them by row ID).
**In daily learning chats:** a fresh chat per topic; start with *"read HANDOFF.md"*; important decisions go into files, not chat; text beats screenshots.

---

## 13. A personal notes file: is it allowed?
The rules allow any AI tool and don't mention personal notes. Community "Orchestrate skill" kits exist on GitHub, but they're unofficial. **Ask the organisers first** and save the reply:
> "Hi! For the December Orchestrate, may participants share their own prepared notes (a checklist, prompt templates and method notes, no code) with their AI assistant during the contest? They'd be visible in our submitted transcript."

If yes, paste it **openly in the first message**. Notes only, no pre-written solution code. `AGENTS.md` always wins.

```markdown
# My contest rules (personal notes, shared openly)
- I make the decisions. Propose 3 designs with trade-offs, then wait for my choice.
- One module per step. After each, run the scorer on the held-out samples and show numbers.
- Never claim a result without the command and its output. Disagree with evidence.
- LLM only for interpretation (free text, images, intent): strict JSON, fixed labels.
- Python for rules, dates, maths, ordering and output format.
- Validate before and after every LLM call; retry bad JSON once; then flag, don't guess.
- Cache LLM answers by row ID; pin model IDs. No hard-coded paths, secrets or dataset hacks.
- Output: exact row count, INPUT ROW ORDER, exact columns/labels; cite evidence.
- Tokens: no whole CSVs; diffs not whole files; short replies unless I ask.
```

---

### Sources
HackerRank Help Center, *HackerRank Orchestrate* (format, Dec 2026 timeline, prizes, submission) · HackerRank Blog, *Behind the Scenes of HackerRank Orchestrate* (sub-weights, tie-breaks, findings) · HackerRank Blog, *Getting better at Orchestrate* (code, prompts, transcript, interview advice) · Past editions: `github.com/interviewstreet/hackerrank-orchestrate-{may26,june26,august26,september26,october26}` · N. Deb Barma, *Orchestrate October 2026: My Learnings* (Medium) · Claude model prices: Anthropic API pricing (Nov 2026) · My October results and post-mortem (private notes)
