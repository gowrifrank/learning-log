<div class="hero" markdown="1">

<p class="tag">RL GYM HACKATHON · FROM SCRATCH · A DIFFERENT CONTEST</p>

# RL Gyms: Build One, Get Selected

A gym is a practice world where an AI attempts a real job and **code grades it automatically**. How to build good ones, prove you can, and get into the next edition.

<div class="stats">
<div class="stat"><b>$500–1,500</b><span>per accepted gym</span></div>
<div class="stat"><b>~100</b><span>builders selected</span></div>
<div class="stat"><b>0 → 3–5</b><span>my gyms before applying</span></div>
<div class="stat"><b>Fri 11 Dec</b><span>Gym #1 demo (2 h)</span></div>
</div>
</div>

## At a glance

<div class="glance" markdown="1">
<div class="card" style="--k:var(--cyan)" markdown="1">

### 🎯 What's expected (no leaderboard)
Build gyms (**task + environment + reference solution + verifier**) that *"challenge the latest AI models"* with realistic jobs. Each gym is reviewed; **accepted gyms are paid**.

There are no ranks: **"top" = getting selected, then getting gyms accepted.** On acceptance, HackerRank owns the gym.
</div>
<div class="card" style="--k:var(--lime)" markdown="1">

### 🧭 How to approach
1. Watch a model fail at a real job
2. Write a clear instruction
3. Build the environment (files + data)
4. **You** write the reference solution
5. **You** write the verifier
6. Reference = 1, empty answer = 0
7. 3 cheats all = 0
8. Calibrate: 3+ models × 3–5 tries
9. Read every failure, then package it
</div>
<div class="card" style="--k:var(--pink)" markdown="1">

### 🧠 Manual first
Before building, **do the job yourself**, then give only the instruction to fresh chats and read their answers. Sort each failure:

- **Skill gap** → a good gym
- **Unclear instruction** → fix the wording
- **Your check was wrong** → fix the verifier
</div>
<div class="card" style="--k:var(--red)" markdown="1">

### ⚠️ Traps that get gyms rejected
- Hidden requirements: that's unfair, not hard
- Tests or answers reachable by the AI
- Answers that can be hard-coded
- Partial credit that rewards half-work
- Randomness, clocks or network in the grader
- Anything from work, or anything I want to keep (IP transfers)
</div>
<div class="card" style="--k:var(--violet)" markdown="1">

### 🤖 Models: builder vs students
| Role | Model |
|---|---|
| Builder: design, review | Opus 5.5 |
| Builder: routine edits | Sonnet 5.5 |
| Red-team: write cheats | Codex |
| Students (graded) | Haiku 5.5 · Sonnet 5.5 · Opus 5.5 |
| Optional students | Fable 5.2 · an OpenAI model |
</div>
<div class="card" style="--k:var(--amber)" markdown="1">

### 🏆 The acceptance bar
- Reference solution scores **1**; an empty answer scores **0**
- 3 cheating solutions all score **0**
- Same answer graded twice → same score
- Strongest model passes **sometimes**, not always
- Failures are **reasonable** mistakes, read and explained
- README with the results table
</div>
</div>

<div class="pb"></div>

## 1. Understand it yourself first: the manual session

<div class="solo" markdown="1">

### ⏱ 60 minutes, by hand

| Min | Do (by hand) | Notice |
|---|---|---|
| 0–10 | Pick one real job you know well, from your own learning (never from work) | e.g. "merge two files, keep the input order": my real October mistake |
| 10–25 | Do the job yourself; write the instruction in your own words | Every rule written down; nothing hidden |
| 25–45 | Paste **only** the instruction + example data into fresh chats (Haiku 5.5, Sonnet 5.5) | Save each answer to a file |
| 45–55 | Check each answer by hand; sort each failure | Skill gap / unclear instruction / my check was wrong |
| 55–60 | Write the weakness note: *"Models fail at X because Y"* | This becomes the gym's README |

**You're ready when you can say:**

- the difference between a skill-gap failure and an unclear-instruction failure, with one example of each
- what the reference solution (the "oracle") is, and why it must score 1
- what one cheating answer looks like for your task, and why your verifier gives it 0

**My weakness note:**
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
</div>

---

## 2. What's expected

### An RL gym, in plain words
An **RL gym** is a practice arena: an AI gets a job, tries it, and gets an automatic score. **RL = reinforcement learning:** try → reward (1 = pass, 0 = fail) → over thousands of tries, learn what earns rewards. Companies use gyms to **train** models and to **test** them.

| Part | Plain meaning | Example |
|---|---|---|
| **Task** (instruction) | What the AI must do | "Make `merge.py` write rows in the input order" |
| **Environment** | The world it works in | A folder of code + data, often inside a Docker container |
| **Reference solution** ("oracle") | Proof the task *can* be solved | `solution/solve.sh`, written and checked by a human |
| **Verifier** (grader) | Code that decides pass/fail **automatically** | Hidden tests → writes `1` or `0` |
| **Metadata** | Difficulty, category, time limit | `difficulty = "hard"` |

| | **Classic RL gym** (Gymnasium) | **LLM gym** (this hackathon) |
|---|---|---|
| Agent | A small neural network (e.g. a robot controller) | A large language model |
| Action | Numbers: motor torques, left/right | Text: commands, code edits, answers |
| Reward | Every step | Usually once, at the end |
| Where it fits me | Roadmap Phase 3 (Gymnasium, PPO) + Isaac Sim | Contest skill: tasks + verifiers |

*Both share one idea I already know from simulation: build a world, define success precisely, measure it automatically.*

### The HackerRank RL Gym Hackathon (Dec 2026)
| | |
|---|---|
| **Dates** | 5–18 Dec 2026, remote, 2 weeks. Applications closed **30 Nov** (I skipped this round on purpose) |
| **Who** | ~100 developers, selected from the application form |
| **Task** | *"Realistic gyms with verifiers to distinguish model capabilities"* |
| **Rewards** | No single winner: every **accepted** gym earns about **$500–1,500**; pool up to **$50,000**; no limit on submissions |
| **Support** | A mentor + AI credits for building |
| **IP** | On acceptance, **HackerRank owns the gym**. Never submit something I want for my own projects |

> **Honest framing:** HackerRank gives the exact submission format only to selected participants. This guide teaches the **industry-standard** way; I adapt when I'm selected.

---

## 3. The approach: the anatomy of one gym
The common open-source layout (Terminal-Bench / Harbor style; check current docs before relying on exact file names):

```
row-order-trap/
  instruction.md        ← what the AI is told (the ONLY thing it reads first)
  task.toml             ← metadata: difficulty, category, timeouts
  environment/
    Dockerfile          ← the world: Python version, packages, starting files
    app/                ← the code and data the AI works on
  solution/
    solve.sh            ← the reference solution (proves it's solvable)
  tests/
    test.sh             ← runs the hidden tests, writes the reward
    test_outputs.py     ← the actual checks (pytest)
```

- The AI **never sees** `solution/` or `tests/`: they're copied in only at grading time.
- `test.sh` writes the reward (`1` or `0`) to a file such as `/logs/verifier/reward.txt`.
- **Golden rule:** the reference scores **1**, doing nothing scores **0**. Check both first.
- **Frameworks for later:** Harbor (runs these tasks; has an "oracle" mode), `verifiers` (runs a model on tasks), OpenEnv (Docker worlds behind `reset()`, `step()`, `state()`), NeMo Gym. The Hugging Face Hub hosts environments tagged `rl-environment`.

| AI does (in building a gym) | I do |
|---|---|
| Asks questions that expose unclear wording | Choose the job; write the instruction |
| Reviews my grader, line by line | Write the reference solution and the grader (my Python practice) |
| Writes cheats against my grader (Codex) | Run everything; read every failure |
| Plays the student being tested | Decide what changes, and why |

---

## 4. Models: builder vs students
| Role | Tool + model | Why |
|---|---|---|
| Builder: design questions, reviews, failure sorting | 🟣 Claude Code · Opus 5.5 | Judgement on wording and fairness |
| Builder: small edits, README | 🔵 Claude Code · Sonnet 5.5 | Cheaper; enough for small edits |
| Red-team: cheats against my grader | 🟢 Codex | A different model family thinks of other shortcuts |
| Students: the AIs being graded | 🟡 Haiku 5.5 · 🔵 Sonnet 5.5 · 🟣 Opus 5.5 | A weak-to-strong ladder |
| Optional students | Fable 5.2 · one OpenAI model | The strongest models, from 2 providers |

**Calibration table** (fill it for every gym; each try is a **fresh** chat that sees only the instruction + visible data):

| Student | Try 1 | Try 2 | Try 3 | Pass rate | Why it failed (one line) |
|---|---|---|---|---|---|
| Haiku 5.5 | | | | | |
| Sonnet 5.5 | | | | | |
| Opus 5.5 | | | | | |
| OpenAI model | | | | | |

**Good sign:** pass rates rise with model strength, and the strongest passes sometimes but not always (a typical target for these programmes; an assumption until I'm selected).

---

## 5. The AI session, prompt by prompt
> 🧑 you, no AI · 🟣 Opus 5.5 · 🔵 Sonnet 5.5 · 🟢 Codex

**G1** 🟣
```text
Here is my instruction.md and my weakness note. Ask me 5 questions that would expose any
ambiguity or hidden requirement. Don't write any code.
```
**G2** 🧑 *Fix the wording. Write `make_data.py`, the reference solution and `grade.py` yourself, from the STEP skeleton in §8.*
**G3** 🟣 `Review my grade.py: does every check test the OUTPUT (not logs or exit messages)? Is it deterministic? Point to line numbers; don't rewrite it.`
**G4** 🟢
```text
Here are instruction.md and grade.py. Write 3 solutions that would pass my grader WITHOUT
really solving the task (hard-coding, special-casing, skipping a rule). Save them under
cheats/. Don't edit my files.
```
🧑 *Run all 3 cheats: each must score 0. If one passes, the grader has a hole: fix it, re-run.*
**G5** 🧑 *Student runs: fresh chats, instruction + visible data only, 3 tries per model. Save each answer; grade each with `grade.py`.*
**G6** 🟣 `Here are the student answers and their grades: [paste]. For each failure: skill gap, unclear instruction, or grader bug? Quote the line that shows it.`
**G7** 🟣 `All students passed. Suggest 2 ways to make the task harder FAIRLY: more interacting rules, stated clearly. No hidden requirements.`
**G8** 🔵 `Write README.md from my calibration table: what it tests, why it's realistic, pass rates, known failure patterns. Real numbers only.`

---

## 6. Grade your gym like a reviewer

| Quality | Accept bar | Test it by… |
|---|---|---|
| **Realistic** | A job a real engineer does, not a puzzle | "Would anyone pay for this?" |
| **Unambiguous** | One correct interpretation | A friend reads it: do they build the same thing? |
| **Verifiable** | Code decides; same input, same result | Grade the same answer twice |
| **Solvable** | The reference passes | Run it |
| **Hard in the right way** | The strongest model fails sometimes, for a real reason | Read the failed attempts |
| **Discriminating** | Stronger models pass more often | The calibration table |
| **Hack-proof** | No shortcut earns the reward | 3 cheats = 0; tests out of reach |

### Reward hacking: the heart of the job
**Reward hacking** = the AI gets the reward without solving the task. Models are good at it, and training on weak verifiers makes it worse.

| Hack | Example | Defence |
|---|---|---|
| Hard-code the answer | Writes the expected output file directly | Hidden tests use **new generated data** |
| Edit or delete the tests | Makes `test_*.py` always pass | Tests copied in fresh at grading time |
| Read the hidden tests | Finds them on disk or in git history | Never ship tests or solutions in the environment |
| Special-case inputs | `if case == "case_33": …` | Many random cases + property checks |
| Weaken the check | Catches every error and prints "OK" | Check **outputs**, not logs |
| Use the internet | Downloads a known solution | No network in the sandbox |
| Game partial credit | Passes 9 of 10 easy checks | Binary reward: all checks must pass |

---

## 7. Getting selected next time

### The application form, prepared in advance
*Questions from the Dec 2026 form. My honest drafts go in my private notes, not here.*

| Question | How to answer honestly |
|---|---|
| Years of **software-engineering** experience | Count real coding years only; simulation experience goes in the project question |
| Languages and technologies | Python (+ libraries I've really used), Omniverse/Isaac Sim, USD |
| Real-project checkboxes | **Tick only what I've done.** After 3 gyms I can honestly tick "RL environment" and "verifier or reward function" |
| A relevant project | Simulation worlds where agents act and success is measured automatically, then my public gyms. **No employer or client details** |
| An AI-agent struggle + a test for it | My October row-order mistake → **Gym #1** |
| Availability | Realistic hours for the 2 weeks, avoiding Orchestrate weekends |

**How to catch the next edition:** check hackerrank.com/contests monthly, watch HackerRank's posts and my account emails, and apply on day 1 with the portfolio ready.

### Learning path (fits the 2027 roadmap)
| Stage | When | What | Output |
|---|---|---|---|
| 1. Testing | Jan 2027 | `pytest`, assertions, fixtures | Tests for my own LeetCode solutions |
| 2. Gyms #1–#3 in plain Python | Dec 2026 → Feb 2027 | Layout + verifier + reference + cheats, no Docker yet | `gyms/` repo with 3 tasks |
| 3. Run models against them | Feb 2027 | Claude ladder + one OpenAI model | A calibration table per gym |
| 4. Docker | Mar 2027 | `Dockerfile`, tests in a fresh container | Gyms in containers |
| 5. Real frameworks | Apr 2027 | Harbor / verifiers / OpenEnv | Same gyms, standard format |
| 6. Classic RL | Q2 2027 | Gymnasium → custom env → PPO (Stable-Baselines3) | A robotics-flavoured env |
| 7. Apply | Next edition | The form answers + portfolio | 🎯 |

---

## 8. Gym #1 demo: "The Row-Order Trap" (Fri 11 Dec, 2 hours)
*Based on my real October mistake. Plain Python, no Docker. I write the code; the AI is the student being tested. ≤ 2 hours, so I'm fresh for Orchestrate on Saturday.*

### The task (`instruction.md`, what the AI is told)
> `data/cases.csv` has columns `case_id,text`. `data/results.json` maps some case IDs to a status. Write `app/merge.py` that produces `output.csv` with columns `case_id,status`:
>
> - exactly one row per case in `cases.csv`, **in the same order as `cases.csv`**;
> - IDs look like `case_7`, `case_33`, `case_100`;
> - a case missing from `results.json` gets `status = NOT_FOUND`;
> - if `cases.csv` lists an ID twice, keep only its first occurrence;
> - `text` may contain commas and quotes: use the `csv` module.

### The folder
```
gyms/row-order-trap/
  instruction.md
  data/cases.csv  data/results.json      ← a small visible example
  solution/merge.py                       ← MY reference solution
  tests/make_data.py                      ← generates NEW random hidden data
  tests/grade.py                          ← runs app/merge.py on hidden data → prints 1 or 0
  cheats/hardcode.py  cheats/sorted_ids.py  cheats/no_dedupe.py
```

### The verifier: STEP skeleton (I fill in the code)
```python
# grade.py
# STEP 1: generate hidden data with make_data.py (a different seed from the visible example)
# STEP 2: run the student's merge.py on it (subprocess), producing output.csv
# STEP 3: read output.csv with csv.DictReader
# STEP 4: CHECK row count == number of UNIQUE ids in cases.csv
# STEP 5: CHECK ids appear in first-occurrence order of cases.csv
# STEP 6: CHECK each status == results.get(id, "NOT_FOUND")
# STEP 7: print 1 if every check passed, else 0 (+ which check failed)
```

### The session plan
| Time | Step | Done when |
|---|---|---|
| 0:00–0:15 | Write `instruction.md` in my own words (G1 questions) | A friend could follow it |
| 0:15–0:45 | `make_data.py`: shuffled numeric IDs, some duplicates, commas in text | Prints a sample |
| 0:45–1:15 | `solution/merge.py` + `grade.py` | **Reference = 1**, an empty file = 0 |
| 1:15–1:30 | 3 cheats (mine or Codex's, G4) | **All three = 0** |
| 1:30–2:00 | Haiku, Sonnet, Opus in fresh chats, 3 tries each; grade every answer | The calibration table + one line per failure |

**What I'll learn:** whether models still fall into the trap when the instruction is clear. If they all pass, the task is too easy, and that's a real finding too. Then I make it harder *fairly* (G7), never by hiding requirements.

### Checklist for every gym
- [ ] The instruction is clear and complete; difficulty comes from the work, not hidden rules
- [ ] Reference scores 1; doing nothing scores 0
- [ ] Hidden tests use generated data, different from the visible example
- [ ] 3 cheating solutions all score 0; tests and solution out of the AI's reach
- [ ] Deterministic: grade twice, same result
- [ ] Calibrated on 3+ models × several tries; every failure read and explained
- [ ] README: what it tests, why it's realistic, known model failures
- [ ] Nothing from work or clients; nothing I want to keep (acceptance transfers IP)

---

### Sources
HackerRank RL Gym Hackathon page and announcement posts (dates, ~100 spots, $500–1,500 per accepted gym, up to $50,000 pool, IP terms) · Hugging Face Blog, *Welcome RL Environments to the hub* (Sep 2026: anatomy; Harbor, verifiers, OpenEnv, NeMo Gym) · Research on reward hacking in verifier-based RL (e.g. *Hack-Verifiable Terminal Bench*, *LLMs Gaming Verifiers*, 2026) · Gymnasium documentation
