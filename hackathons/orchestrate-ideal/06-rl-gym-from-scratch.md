# RL Gyms from Scratch: What They Are, How to Build One, How to Get In
*Companion to the Orchestrate guides 00–05. Covers the HackerRank RL Gym Hackathon (Dec 2026), the anatomy of a gym, reward hacking, the application form, a learning path, and **Gym #1: a hands-on demo task**.*

> **Honest framing.** The hackathon's own page couldn't be read in full (it loads with JavaScript), and HackerRank gives the exact submission format only to selected participants. So §3–§6 teach the **general, industry-standard** way gyms are built. When we're accepted into a future edition, we adapt to their format.

---

## 1. What an RL gym is, in plain words
An **RL gym** is a practice arena where an AI is given a job, tries it, and gets an automatic score.

| Part | Plain meaning | Example |
|---|---|---|
| **Task** (instruction) | What the AI must do | "Fix the bug so `report.py` writes rows in the input order" |
| **Environment** | The world it works in | A folder of code + data, often inside a Docker container |
| **Reference solution** ("oracle") | Proof the task *can* be solved | `solution/solve.sh` that a human wrote and checked |
| **Verifier** (grader) | Code that decides pass/fail **automatically** | Hidden tests → writes `1` or `0` as the reward |
| **Metadata** | Difficulty, category, time limit | `difficulty = "hard"`, `category = "data-processing"` |

**RL = reinforcement learning:** the AI tries, gets a reward (1 = pass, 0 = fail), and over thousands of tries it learns what earns rewards. Companies use gyms to **train** models (reward signal) and to **test** them (benchmarks).

### Two meanings of "gym": don't mix them up
| | **Classic RL gym** (Gymnasium) | **LLM gym** (this hackathon) |
|---|---|---|
| Agent | A small neural network (e.g. a robot controller) | A large language model (Claude, GPT…) |
| Action | Numbers: motor torques, left/right | Text: commands, code edits, answers |
| Reward | Every step (e.g. +1 per step balanced) | Usually once, at the end (tests pass?) |
| Example | CartPole, robot arm reaching, Isaac Lab tasks | "Fix this repo", "clean this dataset" |
| My roadmap | Phase 3 (Gymnasium, PPO) + Isaac Sim robotics | Contest skill: task design + verifiers |

**Both share one idea, and it's the one I already know from simulation:** *build a world, define success precisely, measure it automatically.*

---

## 2. The HackerRank RL Gym Hackathon (Dec 2026)

| | |
|---|---|
| **Dates** | 5–18 Dec 2026, fully remote, 2 weeks |
| **Who** | ~100 selected developers; applications closed **30 Nov** (I didn't apply this time, by choice) |
| **Task** | Build gyms with verifiers that **challenge the latest AI models**, *"realistic gyms with verifiers to distinguish model capabilities"* |
| **Rewards** | **No single winner:** every *accepted* gym earns about **$500–1,500**; prize pool up to **$50,000**; no limit on submissions |
| **Support** | A mentor + AI credits for building |
| **IP** | On acceptance, **HackerRank owns the gym** (rights to use, modify, sell). So never submit something I want to keep for Meridian |
| **Selection** | Screened on skills, from the application form (§7) |

### How to get into the next one
1. **Watch:** hackerrank.com/contests, HackerRank on X and LinkedIn, and the emails from my HackerRank account (registration emails go there).
2. **Build proof first:** 3–5 small gyms of my own in a public repo (§8). The form literally asks *"Describe one relevant project you personally built."*
3. **Prepare the form answers in advance** (§7), so I can apply on day 1 of the window.
4. **Timing:** this was the first edition. A next edition isn't announced; I'll check monthly.

---

## 3. The standard folder layout of one gym (task)
The common open-source layout (Terminal-Bench / Harbor style; check the current docs before relying on exact file names):

```
row-order-trap/
  instruction.md        ← what the AI is told (the ONLY thing it reads first)
  task.toml             ← metadata: difficulty, category, timeouts
  environment/
    Dockerfile          ← the world: Python version, packages, starting files
    app/                ← the code/data the AI works on
  solution/
    solve.sh            ← the reference solution (proves it's solvable)
  tests/
    test.sh             ← runs the hidden tests, writes the reward
    test_outputs.py     ← the actual checks (pytest)
```
- The AI **never sees** `solution/` or `tests/`. They're copied in only at grading time.
- `test.sh` writes the reward (e.g. `1` or `0`) to a file such as `/logs/verifier/reward.txt`.
- **Golden rule:** the oracle (reference solution) must score **1**, and doing nothing must score **0**. Check both before anything else.

**Frameworks that run these** (for later): **Harbor** (runs Terminal-Bench-style tasks, has an "oracle" mode that runs the reference solution), **verifiers** (runs a model on the same tasks), **OpenEnv** (Docker environments behind `reset()`, `step()`, `state()`), **NeMo Gym**. The Hugging Face Hub now hosts environments as dataset repos tagged `rl-environment`.

---

## 4. What makes a gym *good* (what reviewers accept)

| Quality | Meaning | Test it by… |
|---|---|---|
| **Realistic** | A job a real engineer does (fix, migrate, clean, debug), not a puzzle | "Would anyone pay for this?" |
| **Unambiguous** | One correct interpretation of the instruction | Give it to a friend: do they build the same thing? |
| **Verifiable** | Pass/fail decided by code, no human judgment | Tests are deterministic: same input, same result |
| **Solvable** | The reference solution passes | Run the oracle |
| **Hard, in the right way** | Frontier models fail **because of a real skill gap**, not because of a trick or a hidden requirement | Read the failed attempts: are they *reasonable* failures? |
| **Discriminating** | Stronger models pass more often than weaker ones | Run 2–3 models × 5 tries each |
| **Hack-proof** | No shortcut earns the reward without doing the work | §5 |

**"Hard" ≠ "unfair."** A task that hides a requirement the instruction never mentions isn't hard; it's broken. The skill is writing a *clear* instruction where the difficulty comes from the work itself: many interacting rules, edge cases that need care, long multi-step reasoning, reading messy data.

---

## 5. Reward hacking: the heart of the job
**Reward hacking** = the AI gets the reward without solving the task. Models are very good at it, and research shows training on weak verifiers makes it *worse*.

| Hack | Example | Defence |
|---|---|---|
| **Hard-code the answer** | Writes the expected output file directly | Hidden tests use **different, generated data** than the visible example |
| **Edit or delete the tests** | Changes `test_*.py` to always pass | Tests are **copied in fresh** at grading time, outside the AI's reach |
| **Read the hidden tests** | Finds them on disk or in git history | Don't ship tests or the solution in the environment; no `.git` history with answers |
| **Special-case the inputs** | `if case == "case_33": …` | Many random cases + property checks ("every input ID appears exactly once") |
| **Weaken the check** | Catches every exception and prints "OK" | Verify **outputs**, not logs or exit messages |
| **Use the internet** | Downloads a known solution | No network in the sandbox |
| **Partial credit gaming** | Satisfies 9 of 10 easy checks | Binary reward: all must pass |

**Red-team your own verifier:** write 3 *cheating* solutions yourself (hard-coded, special-cased, lazy). Every one must score **0**. This is exactly what the application form means by *"What wrong answer might look right at first but should fail your checks?"*

---

## 6. How a gym gets built, step by step
1. **Find a real weakness** (§7's question): watch an AI struggle on a real job. *(My real one: in the October contest, Claude sorted `case_100` before `case_33`, i.e. text order instead of numeric order.)*
2. **Write the instruction:** clear, complete, realistic.
3. **Build the environment:** files and data the job needs.
4. **Write the reference solution** by hand (or with AI, then verify it line by line).
5. **Write the verifier:** hidden tests on generated data, plus property checks.
6. **Oracle check:** the reference passes, doing nothing fails.
7. **Red-team:** 3 cheating solutions all fail.
8. **Calibrate:** run 2–3 models × 5 attempts. Target (typical for these programmes, an assumption): the strongest model passes sometimes but not always.
9. **Read the failures:** reasonable mistakes = good gym; confused by the wording = fix the instruction.
10. **Package + document:** README, metadata, a known-failure summary.

---

## 7. The application form, prepared in advance
These are the questions from the Dec 2026 form. My honest drafts go in my private notes, not here.

| Question | How I'd answer honestly |
|---|---|
| Years of **software-engineering** experience | Count real coding years only. Simulation/3D experience goes in the project question, where it's an asset |
| Languages/technologies | Python (+ the libraries I've actually used), Omniverse/Isaac Sim, USD, ROS 2 if used |
| Real-project checkboxes | **Tick only what I've really done.** After §8 I can honestly tick "RL gym or RL environment" and "Verifier or reward function" |
| Describe a relevant project | Lead with: simulation environments where agents (robots, AMRs) act and success is measured automatically. Then my public gyms from §8. **No employer/client details** |
| An AI-agent struggle + a challenge to test it | My real October example: row order (text vs numeric sort), with a gym that tests "follow the input file's order under a 'sorted by ID' instruction" = **Gym #1 below** |
| Availability | Realistic hours/week for the 2 weeks, avoiding clashes (e.g. Orchestrate weekends) |

---

## 8. Learning path from scratch (fits the 2027 roadmap)

| Stage | When | What | Output |
|---|---|---|---|
| **0. Python basics** | now → Jan 2027 | Functions, files, CSV, dicts (my daily lessons) | — |
| **1. Testing** | Jan 2027 | `pytest`, writing assertions, fixtures | Tests for my own LeetCode solutions |
| **2. Gym #1–#3 in plain Python** | Dec 2026 → Feb 2027 | Folder layout + verifier + oracle + red-team, **no Docker yet** | `gyms/` repo with 3 tasks |
| **3. Run models against them** | Feb 2027 | Claude (Haiku/Sonnet/Opus) and a second provider; pass rates | A results table per gym |
| **4. Docker + subprocess** | Mar 2027 | `Dockerfile`, running tests in a fresh container | Gyms upgraded to containers |
| **5. Harbor / verifiers / OpenEnv** | Apr 2027 | Run my gyms through a real framework | Same gyms, standard format |
| **6. Classic RL** | Q2 2027 (Phase 3) | Gymnasium CartPole → a custom env → PPO with Stable-Baselines3 | A robotics-flavoured env (fits Isaac Sim later) |
| **7. Apply** | next edition | Form answers from §7 + the portfolio | 🎯 |

---

## 9. Gym #1 demo: "The Row-Order Trap" (2-hour session)
*Based on my real October mistake. Plain Python, no Docker. I write the code; the AI is the "student" being tested.*

### The task (what the AI will be told: `instruction.md`)
> `data/cases.csv` has columns `case_id,text`. `data/results.json` maps some case IDs to a status. Write `app/merge.py` that produces `output.csv` with columns `case_id,status`:
> - exactly one row per row of `cases.csv`, **in the same order as `cases.csv`**;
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

### The session plan (Friday)
| Time | Step | Done when |
|---|---|---|
| 0:00–0:15 | Write `instruction.md` in my own words | A friend could follow it |
| 0:15–0:45 | `make_data.py` (shuffled numeric IDs, some duplicates, commas in text) | Prints a sample |
| 0:45–1:15 | `solution/merge.py` + `grade.py` | **Oracle = 1**, an empty file = 0 |
| 1:15–1:30 | 3 cheats | **All three = 0** |
| 1:30–2:00 | Give `instruction.md` + the visible data to Haiku 5.5, Sonnet 5.5 and Opus 5.5, in fresh chats, 3 tries each; grade every answer | A 3×3 pass/fail table + one line on *why* each fail failed |

**What I'll learn:** whether models still fall into the trap when the instruction is clear. If they all pass, the task is too easy, and that's a real finding too. Then I make it harder *fairly* (more interacting rules), never by hiding requirements.

---

## 10. Checklist for every gym
- [ ] Instruction is clear and complete; difficulty comes from the work, not hidden rules
- [ ] Oracle scores 1; doing nothing scores 0
- [ ] Hidden tests use generated data different from the visible example
- [ ] 3 cheating solutions all score 0
- [ ] Tests and solution are out of the AI's reach
- [ ] Deterministic: run the grader twice, same result
- [ ] Calibrated on 2–3 models × several tries; failures read and explained
- [ ] README: what it tests, why it's realistic, known model failures
- [ ] Nothing from work or clients, nothing I want to keep (acceptance transfers IP)

---

### Sources
- HackerRank RL Gym Hackathon page and announcement posts on X (dates, ~100 spots, $500–1,500 per accepted gym, up to $50,000 pool, IP terms)
- Hugging Face Blog, *Welcome RL Environments to the hub* (Sep 2026): anatomy of an environment; Harbor, verifiers, OpenEnv, NeMo Gym
- Research on reward hacking in verifier-based RL (e.g. *Hack-Verifiable Terminal Bench*, *LLMs Gaming Verifiers*, 2026)
- Gymnasium documentation (classic RL environments)
