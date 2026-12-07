# Orchestrate: AI Workflow, Models and Chats
*Companion to the five per-contest guides (01–05). Read this one first: it explains the tools, the models and the chat set-up that every "ideal contest" script uses.*

> **What the scripts in 01–05 are.** They are *model* transcripts written after the fact: what I *should* type, in what order, with which model, and what a good answer looks like. The AI replies are **illustrative outcomes**, not real runs. Any "v1 → 81%" numbers are examples of how to report progress, not real scores.

---

## 1. The three roles (and why not one giant chat)

| Role | Tool | Model | Job | Edits code? |
|---|---|---|---|---|
| **A. Builder** | Claude Code (VS Code or terminal) | **Opus 5.5** for understanding, design and hard bugs → **Sonnet 5.5** for routine edits | Reads the repo, writes code in small steps, runs the scorer | ✅ Yes, the only one that does |
| **B. Reviewer** | Codex CLI (OpenAI), separate terminal, same folder | OpenAI's current top coding model | Strict grader: reads spec + output + code, lists violations, **never edits** | ❌ No |
| **C. Interview coach** | A **fresh** Claude Code session at the end (same folder) | Opus 5.5 | Asks the 8 interview questions, scores my spoken answers | ❌ No |

**Why three, not one:**
- **One builder only.** Two AIs editing the same files at once overwrite each other. Codex reviews; Claude builds.
- **A different model family as reviewer** catches mistakes the builder is blind to (each model has its own habits).
- **A fresh session for the interview** starts clean and doesn't drag 200k tokens of build history into every answer.
- **All three run in the contest folder**, so every one of them appends to the same `log.txt` as `AGENTS.md` requires. The judge sees `tool=claude-code / model=claude-opus-5-5` on some turns, `tool=claude-code / model=claude-sonnet-5-5` on others, and `tool=codex` turns too. **That *is* orchestration**, which is what the contest is named after.

**Why not three separate chats solving the same problem in parallel?** You'd triple the tokens, get three different designs, and spend the night merging them. Parallel exploration only makes sense for *questions* ("give me 3 designs"), and one model can do that in one turn.

---

## 2. Which Claude model when

| Model | API price (input / output per 1M tokens) | Use it for | Don't use it for |
|---|---|---|---|
| **Opus 5.5** | $4 / $20 | Understanding the statement, the 3-design comparison, the scorer, tricky logic (dates, ordering, identity linking), hard bugs, the evaluation report, interview coaching | One-line renames, re-running commands |
| **Sonnet 5.5** | $2 / $10 | Routine edits ("add a column", "rename", "write the README from these facts"), fixing a failing test it can see, formatting | The first design decision; subtle maths |
| **Haiku 5.5** | $0.10 / $0.50 | **Inside your agent** for bulk, simple per-row calls: label a message type, pull an amount from a short text, detect language | Building the project; anything needing multi-step reasoning |

**Switching in Claude Code:** type `/model` and pick one. One session, different model per turn. The log records the model for each turn. A good rhythm:
1. Opus: understand → design → scorer → first version of the hard component.
2. Sonnet: the many small follow-up edits.
3. Back to Opus when a score drops for a reason you can't see, or for the evaluation report.

**Inside the agent you build (runtime):**
- Text-only classification across many rows → **Haiku 5.5** (cheapest) or Sonnet 5.5 if Haiku's sample score is clearly lower.
- **Images, PDFs, screenshots, voice transcripts** → Sonnet 5.5 or Opus 5.5 (all current Claude models read images and PDFs; audio must be transcribed first by a speech-to-text tool).
- **Always** measure on the sample file before choosing: "Haiku 88%, Sonnet 92%, cost 20× apart" is exactly the kind of sentence judges love.

---

## 3. Using Claude and OpenAI together

| Moment | Claude Code (builder) | Codex (reviewer) |
|---|---|---|
| After the 3-design proposal | — | "Here's the statement and these 3 designs. Which one fails which rule? Don't write code." |
| After v1 scores on the sample | — | "Audit `output.csv` against the spec. List every violation with row IDs." |
| Before submit | Fix only the violations **I** approve | Re-audit the final `output.csv`, the zip contents, the README run command |
| Interview prep | — | Optional second interviewer: different questions, different style |

**Rules for working with both:**
1. Codex **reads only**. Say it in every prompt: *"Don't edit any files."*
2. I paste Codex's list into Claude myself and **choose** which items to fix, with a reason. (This is a transcript highlight: me judging between two AIs.)
3. If they disagree, ask each for evidence: *"Show me the row and the rule."* The one with proof wins.
4. Codex reads `AGENTS.md` natively, so its turns also land in `log.txt`. Check this once at the start.

**Using the agent's runtime API (inside your code):** pick **one** provider for the agent itself, to keep the code simple. Claude is the natural choice here. Two providers inside the agent only make sense if you can show a measured reason.

---

## 4. Chat hygiene that scores transcript points

**Good prompt shape:** *Context → Task → Constraints → Done when.*
> "We're on step 3 of 6 (LLM extraction). Add `extract.py` that sends each row's `request_text` to `claude-haiku-5-5` and returns JSON `{intent, language, confidence}`. Use structured output, cache answers in `.cache/llm.json` by row ID, retry once on bad JSON. **Done when** `python evaluate.py` shows intent accuracy on the sample file."

**Phrases that show I'm driving:**
- "I choose design B because…"
- "Before you change anything, show me the 3 worst sample rows and why they fail."
- "That claim needs proof: show me the file and line."
- "No. That's dataset-specific (it matches one sample's timestamp). Make it a general rule."
- "Here's how I'd explain this module: … Correct me."

**Phrases that lose points:** "do everything", "work on this while I'm away", "narrate it to me", "make the log look professional", long off-topic chats.

---

## 5. The `AGENTS.md` log (what the judge actually reads)
Every edition ships an `AGENTS.md` that makes each AI append, after every one of my messages:

```text
## [2026-12-12T18:42:00+05:30] Choose design B (LLM extract + rules)

User Prompt (verbatim, secrets redacted):
I choose design B because ...

Agent Response Summary:
Created extract.py ... scored 26/32 on samples ...

Actions:
* created code/extract.py
* ran python code/evaluate.py

Context:
tool=claude-code
model=claude-opus-5-5
...
```

- **My prompt is copied word for word.** Write every prompt as if a judge will read it, because one will.
- `tool=` and `model=` must be **exact** (never "AI" or "unknown"). Check the first entry yourself.
- **Never paste API keys** into the chat: they'd end up in the log.

---

## 6. Token budget for a 24-hour contest

| Habit | Saves |
|---|---|
| Point at files (`@dataset/sample.csv`) instead of pasting them | The biggest saving: a pasted CSV can be 50k tokens |
| Ask for `head -5`, counts, `value_counts()`, not "show me the data" | Most of the exploration cost |
| "Edit only X; don't reprint the file" | Output tokens on every edit |
| `/compact` at about 60% context; `/clear` + a 10-line `handoff.md` between big phases | Keeps answers sharp late at night |
| Sonnet for routine edits | About half of Opus's cost per turn |
| Inside the agent: rules first, LLM only for the ambiguous rows; cache by row ID; Haiku first | Runtime API cost (and you can quote it in the usage report) |
| Prompt caching for the fixed system prompt + label list | Cached input costs ~10% of normal |
| The Message Batches API for the final full run (if time allows) | 50% of the runtime cost; results come back in any order, so key them by row ID |

---

## 7. The standard first message (paste it at 18:00, after reading the problem)

```text
I've read problem_statement.md and the sample output myself. My understanding:
- Input: <one line>
- Output: <columns>, one row per <id>, in the input file's order
- Labels: <allowed values>
- Graded on: <what the Evaluation section lists>
- Deliverables: code.zip (+ evaluation/ …), output.csv, chat transcript, interview
Traps I noticed: <row order, label spelling, date rules, ...>

Plan: you and I will work in 6 steps: understand → design → scorer → build → review → deliver.
Step 1 now: confirm or correct my summary. Then give me 3 designs with trade-offs.
Don't write code yet.
```
