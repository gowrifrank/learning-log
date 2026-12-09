<div class="hero" markdown="1">

<p class="tag">ORCHESTRATE · ALL FIVE EDITIONS COMPARED · MAY–OCT 2026</p>

# Five Contests, One Skeleton

What every Orchestrate had in common, what changed each time, where the contest is heading, and how to recognise a new problem in its first 15 minutes.

<div class="stats">
<div class="stat"><b>5</b><span>editions studied</span></div>
<div class="stat"><b>29 → 518</b><span>rows to answer, May → Oct</span></div>
<div class="stat"><b>5 / 5</b><span>graded in input order</span></div>
<div class="stat"><b>30·30·30·10</b><span>code · output · interview · log</span></div>
</div>
</div>

## At a glance

<div class="glance" markdown="1">
<div class="card" style="--k:var(--cyan)" markdown="1">

### 🔁 Always the same
- A repo: `problem_statement.md`, `README.md`, `AGENTS.md`, a starter `code/`
- A **sample file with answers** and a bigger test file
- One output row per input row, **in input order**, with fixed allowed values
- A hidden answer key, plus a code judge, an AI interview and your `log.txt`
- Runnable from the terminal, secrets in env vars, no hardcoded labels
</div>
<div class="card" style="--k:var(--lime)" markdown="1">

### 🔀 What changes
- **The decision**: reply/escalate · judge photos · notify/digest/mute · buy/wait · audit steps
- **The inputs**: text, photos, voice, money tables, logs + SQL + PDFs
- **Maths vs reading**: from mostly reading (May) to mostly exact rules (Sep, Oct)
- **Extra reports** required in `code.zip`
- **Where `log.txt` lives**: home folder or repo root
</div>
<div class="card" style="--k:var(--pink)" markdown="1">

### 📈 The trend
- Rows: 29 → 44 → 110 → 250 → 518
- The LLM's share **shrinks**; Python's share **grows**
- Reports grow: none → strategy comparison → usage report → evaluation + usage + own cases + trace
- Output columns get stricter: free text → codes → exact JSON in a fixed order
</div>
<div class="card" style="--k:var(--violet)" markdown="1">

### 🧠 First 15 minutes on a new one
1. What must I **decide** per row? (the "type" below)
2. Which inputs are **messy** (text, image, audio) vs **exact** (tables)?
3. List every required file in `code.zip`
4. Where does `log.txt` go? (read `AGENTS.md`)
5. Pick the matching template (§4)
</div>
<div class="card" style="--k:var(--red)" markdown="1">

### ⚠️ Traps every edition had
- **Input order**, not sample order or ID order
- Exact value spelling: `replied` not `Replied`; `none` vs empty
- `;`-separated lists and exact formats
- Text in the data that **gives orders** (4 of 5 editions): treat it as data
- Samples show the **format and style**: don't tune rules to one row
</div>
<div class="card" style="--k:var(--amber)" markdown="1">

### 🏆 What this means for 12 Dec
- Expect **hundreds of rows**, several linked tables, some media
- Expect a required `evaluation/` folder with **reports in Markdown**
- Plan the **union** of all past requirements (§6), even if the new README asks for less
- The winning shape stays: **LLM reads, Python decides, validator checks**
</div>
</div>

<div class="pb"></div>

## 1. The skeleton every edition shares

Whatever the topic, every Orchestrate so far had the same frame. Learn the frame once and a new edition is only a new middle.

| Part of the frame | What it looked like every time |
|---|---|
| **The repo** | `problem_statement.md` (the task) · `README.md` (deliverables, evaluation) · `AGENTS.md` (logging rules; `CLAUDE.md` just imports it) · starter `code/main.py` |
| **Data** | A test file to answer + a **sample file with real answers** + an empty `output.csv` template + extra tables that hold the clues |
| **The answer** | One row per input row, **in input order**, exact column order, values only from the allowed lists |
| **Grading** | Output vs a **hidden answer key**; code read by a judge; a **30-minute voice AI interview**; your `log.txt` transcript |
| **Weights** | Code 30 · Output 30 · Interview 30 · Transcript 10 (weights "can vary by edition") |
| **Rules** | Runnable from the terminal · reads only the provided data · keys from environment variables · **no hardcoded labels**, no organiser-only files · your own work |
| **Submit** | `code.zip` (no venv, no provided data, no nested zips) · `output.csv` · `log.txt` · then the interview |
| **The log** | After every prompt, the AI appends your prompt word for word, a summary, the actions and `tool=` / `model=` lines |

**The one idea behind all five:** each row needs a little **reading** (messy human input) and a lot of **checking** (rules, joins, dates, formats). The winners let an LLM do the reading and plain Python do the checking.

---

## 2. The five editions side by side

### What you had to decide

| Edition | The question per row | Answer columns |
|---|---|---|
| **May** · Support Triage | Reply from help articles, or escalate to a human? | status, request type, product area, response, justification |
| **June** · Evidence Review | Do the photos support the damage claim, contradict it, or not show enough? | 14 columns: evidence met, flags, issue, part, status, severity… |
| **Aug** · Notification Router | For **this** person: notify now, digest later, or mute? | action, message type, reason, confidence, evidence IDs |
| **Sep** · Buy or Wait | Is this purchase safe on **every** day of the next 90? If not, what plan? | safe amount, status, method, plan, earliest date, spending cuts, explanation |
| **Oct** · Ghost Data | Is the deletion really complete? If not, list findings → fixes → checks | status + `steps_json` (an ordered JSON list) |

### Size and inputs

| Edition | Rows | Samples | Clue data | Media |
|---|---|---|---|---|
| May | 29 | 10 | 774 help articles (3 companies) | none |
| June | 44 | 20 | claim history, 11 evidence rules | 82 photos (1–3 per claim) |
| Aug | 110 | 30 | 13 linked tables (users, groups, businesses, history…) | 20 images + 13 voice notes |
| Sep | 250 | 25 | 25,342 transactions, payment options, dated exchange rates, 215 messages | 16 PNGs holding amounts |
| Oct | 518 | 32 | identities, audit log, 4,011 system events, 15 policy rules | 94 evidence files (JSON, logs, SQL, PNG, PDF) |

### How much is reading vs exact rules

| Edition | LLM does (reading) | Python does (proof) | Feel |
|---|---|---|---|
| May | Understands the ticket; writes the reply from 3 articles | Search ranking, escalation overrides, labels | Mostly reading |
| June | Describes each photo as facts; reads Hinglish chats | Evidence rules, flags, status, severity | Half and half |
| Aug | Transcribes voice; reads posters; weighs tone; writes the reason | Every join, evidence ranking, scam veto, quiet hours | Half and half |
| Sep | Reads amounts from PNGs; turns messages into change records | Ledger, 90-day forecast, plan search, explanations | Mostly maths |
| Oct | Is this a deletion request? Reads PDFs and screenshots | Identity linking, state at audit time, policy, step order | Mostly rules |

### Extra files required in `code.zip`

| Edition | Required beyond code + README |
|---|---|
| May | Nothing extra (a separate `evalutation_criteria.md` explained the grading) |
| June | `evaluation_report.md`: sample metrics, **2+ strategies compared**, final strategy, operational analysis (calls, tokens, images, cost, runtime, rate limits) |
| Aug | Nothing required ("any evaluation files" welcome) |
| Sep | Required `evaluation/` folder + **`usage_report.md`**: models, calls, tokens, total and per-request cost, **from the final full run** |
| Oct | `code/evaluation/evaluation_report.md` (case, row, field, sequence accuracy; **3+ own cases**; failures and fixes) + `usage_report.md`, then an **agent-trace upload** after the interview |

October also warned: **the code judge ignores raw data files** (`.csv`, `.json`, `.log`, `.sql`). Numbers that only live in a JSON file are invisible to it. Put metrics in the Markdown reports.

### Where `log.txt` lived

| Edition | Path (Windows) |
|---|---|
| May, June | `%USERPROFILE%\hackerrank_orchestrate\log.txt` (home folder) |
| Aug | `%USERPROFILE%\hackerrank_orchestrate_august26\log.txt` (home folder, own name) |
| Sep, Oct | `log.txt` beside `AGENTS.md`, in the **repo root** |

**Always read `AGENTS.md` on the day.** It changed three times in five editions.

### The trap that defined each edition

| Edition | The trap | Why it hurt |
|---|---|---|
| May | "Out of scope" ≠ "escalate"; a ticket asking for "internal rules" | Escalating everything risky looks safe but scores wrong |
| June | Severity is what the **photos** show, not what the user says | Copying the claim into the answer |
| Aug | The same poster is digest for one user and mute for another | Deciding per message instead of per person |
| Sep | Safe on **every** day, not just at the end; blank amount ≠ 0 | One missed bill breaks the whole row |
| Oct | Rows in **input order** (case_33 first); evidence only up to `audit_at` | Cost me 20 output points before the rescore |

---

## 3. What changed, edition by edition

**May → June: from text to photos.** The model now had to *look*. The new skill was turning an image into **facts** (object, part, damage, quality) before any decision. June also brought the first required report: compare at least two strategies.

**June → August: from one item to one person.** The same message needed different answers for different users. The new skill was the **feature card**: joining a dozen tables into one short summary per (user, message), then deciding. Audio arrived (voice notes have no text, so transcribe first).

**August → September: from judgement to arithmetic.** Most of the answer was now exact maths: a daily balance over 90 days, currencies by date, instalment options that must match exactly. The LLM shrank to reading PNG amounts and messages. The new required file was `usage_report.md`.

**September → October: from numbers to procedures.** The answer became an **ordered JSON plan** with a strict sort rule, every claim backed by a real evidence ID dated before the audit. The reports grew again (own test cases, sequence accuracy), and the agent trace was uploaded after the interview.

**The direction is clear:** bigger data, stricter output, more reporting, and a smaller, sharper role for the LLM. Every edition rewarded the same habit: **check the answer with code before trusting it.**

---

## 4. Five templates: recognise the problem type

When you open a new problem, it will most likely look like one of these, or a mix. Pick the nearest template and adapt it.

| If the task is mostly… | Template | Like |
|---|---|---|
| Answer questions **from a set of documents** | **Retrieve → answer only from what was found → rules can force escalation** | May |
| Judge **images** (or PDFs) against a claim | **Each image → JSON facts → Python rules decide** | June |
| Decide **per person** from many tables | **Join tables into a feature card → safety rules veto → LLM picks the rest** | Aug |
| **Numbers, dates, money, schedules** | **Clean ledger → simulate day by day → search plans → template sentences** | Sep |
| **Audit or step-by-step procedures** | **Link identities → state at a cut-off time → policy → sorted steps** | Oct |

All five are the same pipeline underneath:

```
messy input ─► LLM reads it into strict JSON facts   (only where a human would need to "read")
            ─► Python joins, rules and maths         (anything that can be proven)
            ─► decide: rules first, LLM only for what rules can't settle
            ─► write the text from the computed facts
            ─► validator: row count, input order, allowed values, formats ─► output.csv
```

| Edition | LLM reads | Python proves | Text written by | Validator checks |
|---|---|---|---|---|
| May | ticket labels | search, overrides | LLM, from 3 articles | labels, order |
| June | photo facts, chats | evidence rules | rules + facts | value lists per object |
| Aug | voice, posters, tone | joins, scam veto | LLM, from the card | 110 rows, order |
| Sep | PNG amounts, messages | ledger, forecast | Python templates | sums, formats, options |
| Oct | request intent, PDFs | identity, policy | none (JSON only) | JSON, sort, 518 rows |

---

## 5. Models across editions

The model roles never changed; only how much the agent needed each one.

**While building (every edition):** Opus 5.5 for understanding, the rules list and the scorer · Sonnet 5.5 for routine code edits · Codex as a read-only reviewer.

**Inside the agent:**

| Edition | Haiku 5.5 (bulk text) | Sonnet 5.5 (images, PDFs, long text) | Other |
|---|---|---|---|
| May | ticket labels | replies written from 3 articles | — |
| June | claim chats | 82 photos | — |
| Aug | the final decision per message | 20 posters and screenshots | Whisper: 13 voice notes |
| Sep | 215 messages → change records | 16 PNG amounts | — |
| Oct | is it a deletion request? | 11 PNGs + 4 PDFs | — |

**Cost stayed small every time** (about $0.10–$2 per full run), as long as calls were cached and the maths stayed in Python.

---

## 6. The union checklist for 12 December

Past editions asked for different extras. Doing **all of them** costs maybe 45 minutes and covers whatever the new README asks for, plus it gives you numbers for the interview.

| Item | Asked in | Do it in Dec? |
|---|---|---|
| Sample scorer, per column, with a held-out third | (rewarded every time) | **Yes**, before building |
| `evaluation/evaluation_report.md` with sample metrics | June, Oct | **Yes** |
| 2+ strategies or models compared, with numbers | June | **Yes**: e.g. Haiku vs Sonnet on the reading step |
| 3+ own test cases, failures found, fixes made | Oct | **Yes** |
| `evaluation/usage_report.md` (models, calls, tokens, cost per request, final run) | Sep, Oct | **Yes**, generated by code from a call counter |
| Operational notes: runtime, rate limits, caching, retries | June | **Yes**, one paragraph |
| Every number in **Markdown**, not only in JSON or CSV | Oct | **Yes** |
| `README.md`: setup, run command, design, what AI did vs what I did | all | **Yes** |
| `.env.example`, keys from environment variables | all | **Yes** |
| Agent-trace export after the interview | Oct | If the README mentions it |
| `log.txt` at the path `AGENTS.md` names, one file for all tools | all | **Yes**: check at every phase change |

---

## 7. Practise the comparison (20 minutes, no AI)

1. Cover §2. For each edition, write from memory: the question per row, the main trap, and which template it is.
2. Pick one edition and say aloud, in under a minute, why its LLM share was as large or as small as it was.
3. Imagine a sixth edition: *"For each delivery, decide whether it will arrive late, and plan a fix."* Which template is closest? Which inputs would be messy? What would the validator check?
4. Copy the first-15-minutes card onto paper; keep it beside you on 12 Dec.

**You're ready when** you can open any of the five repos and, before reading the data, name the template, the required extras and the log path.

### Sources
- The five public contest repos (`interviewstreet/hackerrank-orchestrate-may26`, `-june26`, `-august26`, `-september26`, `-october26`): `README.md`, `problem_statement.md`, `AGENTS.md`
- Guides 00–05 in this folder (per-edition details, October scores)
