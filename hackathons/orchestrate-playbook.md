# HackerRank Orchestrate: the Road to Rank 1
*How I'll approach the next editions step by step, what the judges actually reward, and how to use AI tokens well. Written 7 Dec 2026, before the December edition.*

> **Honest framing.** Nobody can promise first place. The top 3 in October scored 87.6–88.6 out of 100. My October score was **55.6 (rank 1,134 of 4,090)**. My Output CSV score (28.5/30) already matched the winners'. **All 33 points of the gap were lost on the human parts:** the interview, the code quality and the chat transcript. This playbook is about closing that gap.

---

## 1. The contest in one page

| | |
|---|---|
| **Format** | 24 hours, solo. Build an **AI agent** that solves a business problem from a dataset, then do a **30-minute voice interview with an AI judge** |
| **December 2026** | Starts **Sat 12 Dec, 6:00 PM IST** → ends **Sun 13 Dec, 6:00 PM IST**. Interview closes **Sun 13 Dec, 7:00 PM IST**. Results **15 Dec** |
| **AI tools** | Any are allowed (Claude Code, Codex, Cursor…). The official `AGENTS.md` makes every tool log your conversation to `log.txt` |
| **Prizes** | 1st: Claude Max + Codex Pro, 6 months each · 2nd: 3 months each · 3rd: 2 months each · 4th: Codex Pro 2 months · 5th: Codex Pro 1 month · everyone: badge, certificate, 10 AI mock-interview credits |
| **Submit** | 3 files (≤ 50 MB each): **code zip**, **output file**, **chat transcript** (`log.txt`). Then the interview. Then upload the agent trace if asked |

### How the score is made (official)

| Part | Weight | What the judge looks at (official sub-weights) |
|---|---|---|
| **Code zip** | 30 | Architecture 30 · prompt & tool craft 30 · robustness 25 · engineering rigour 15. *"We reward only what is observable in the source code"*: README claims don't count |
| **Output file** | 30 | Accuracy against a hidden answer key, plus a safety score. **Empty or generic justifications are capped at about 70%** |
| **AI interview** | 30 | Technical depth 40 · problem understanding 25 · communication 20 · honesty 15. **Short answers scored lower** |
| **Chat transcript** | 10 | Direction & architecture 35 · technical specificity 25 · iteration & verification 25 · safety & edge cases 15 |

**Tie-break order:** interview → code → output → transcript. *The interview decides ties, so it matters most.*

From HackerRank's own analysis of the first edition: Claude Code users made up **44% of the top 50** (14% of all entrants), but *"behaviour, not the tool"* made the difference.

---

## 2. All five past problems, and the pattern behind them

| Edition | Problem | Input → output | The hard part |
|---|---|---|---|
| **May 26** | Multi-Domain Support Triage | Support tickets (HackerRank / Claude / Visa) → status, product area, reply, justification, request type | Answer **only from the given documents** (retrieval); know when to escalate; ignore malicious text in tickets |
| **June 26** | Multi-Modal Evidence Review | Damage claims + photos (car / laptop / package) → supported / contradicted / not enough info, issue, part, severity, image IDs | **Reading images**; images beat the user's story; history adds risk but can't override clear evidence |
| **Aug 26** | Message Notification Router | WhatsApp messages (text, posters, voice notes) → notify / digest / mute, reason, confidence, evidence IDs | **Personalisation** per user; scams always muted; urgent mentions in muted groups |
| **Sep 26** | Buy or Wait? | "Can I afford this?" + balances, transactions, rates → safe amount, status, payment plan with dates, spending cuts | **Exact arithmetic over time** (cash-flow forecast); currency conversion; minimum balance on *every* day |
| **Oct 26** | Ghost Data Still Exists | Deletion requests + records across systems → COMPLETE / INCOMPLETE / NOT_APPLICABLE, ordered remediation steps | **Linking identities** over time; policy table; step ordering; only evidence before the audit date |

### The pattern: every edition is the same shape
1. **Messy, real-world input:** free text, sometimes images, PDFs or voice, sometimes in several languages, sometimes with traps (prompt injection, scams, misleading subjects).
2. **Strict rules:** a policy table, allowed labels, ordering rules, dates.
3. **One CSV row per input row,** with fixed columns, fixed labels and a written **justification** that cites evidence.
4. **A sample file with worked answers.** This is the most important file in the contest.

**So the winning design is almost always the same:**
> **AI where interpretation is needed, plain code where proof is needed.**
> The LLM reads the messy parts (intent, images, free text) and returns **structured JSON**. Deterministic Python applies the rules, the maths, the ordering and the output format. A validator checks every row.

---

## 3. The procedure, hour by hour

### Before the contest (days before)
- [ ] **Ask the organisers on Discord or support** whether personal notes or a playbook may be shared with the AI during the contest (see §7). Save their answer.
- [ ] API credit loaded ($5–10, auto-reload **off**), key goes only in a git-ignored `.env`.
- [ ] Interview device: camera and mic tested **on hackerrank.com** in Chrome.
- [ ] Do one **past edition** as a timed mock (the repos are public: `github.com/interviewstreet/hackerrank-orchestrate-<month>26`).
- [ ] Sleep well on Friday night.

### Phase 1: UNDERSTAND (first 60 min, no code at all)
1. Read `problem_statement.md` **yourself**, top to bottom.
2. Open the **sample input and sample output** side by side (§4 shows how in Excel).
3. Hand-trace **2–3 sample rows**: one easy and one hard. For each, write *why* the answer is what it is.
4. Type into the AI chat, **in my own words**: what goes in, what comes out, the allowed labels, what is graded, which deliverables are due.
5. Write the **trap list**: row order, row count, exact column names, date cut-offs, "only use evidence from…", label spelling, empty-list rules.

> This one message is worth more transcript points than anything else in the contest. It proves I understand the problem.

### Phase 2: DESIGN (30–45 min)
- Ask for **3 designs with trade-offs. No code yet.**
- **I choose one and write why** in the chat.
- Decide where the LLM sits and where the rules sit. Decide the JSON schema the LLM must return.
- Decide the **evaluation**: a script that scores my output against the sample file, field by field.

### Phase 3: BUILD in small steps (4–6 h)
One component per prompt, in this order:
1. Load the data + **the scorer** (build it first, so every later step gets a number).
2. A rules-only baseline → score it.
3. The LLM step (structured JSON, fixed labels, *"if unsure, say so"*) → score it.
4. The validator (labels allowed? JSON parses? every ID present? order correct?).
5. Write the output in the **exact** format.

After each step: run the scorer, then **I explain the component back in 3 lines**. Keep `iterations.md` going: *"v2: 81% → found X → fixed Y → 90%"*. That file becomes the interview story **and** the evaluation report.

### Phase 4: REVIEW with a second AI (30 min)
Ask Codex (or a fresh Claude session) to act as a **strict grader**: *"Here is the spec and my output. List every rule violation with row numbers. Don't change code."* Then **I** decide which fixes to accept.

### 😴 Sleep (5–6 h, non-negotiable)
In October I did the interview at 3 AM after no sleep and scored 8.7/30. Rested beats extra coding.

### Phase 5: IMPROVE + DELIVERABLES (morning)
- Fix the 3 worst sample cases.
- Add **3+ custom test cases** I invented (edge cases I can explain).
- README (setup, `.env`, run command, expected files), evaluation report from **real numbers**, limitations section.

### Phase 6: PRE-SUBMIT CHECK (run it twice)
- [ ] Row count = the input's row count
- [ ] **Row order = the input file's order** (compare the first 5 IDs; October's text-order mistake cost 20 points before rescoring)
- [ ] Exact column names and order; labels only from the allowed set
- [ ] Every justification cites evidence (IDs, files, dates), with no generic text
- [ ] JSON fields parse
- [ ] **Unzip the code zip into a fresh folder and run it from the README.** (One October entrant got 0/30 for the code because of the zip.)
- [ ] The zip holds no dataset, `.env`, keys, `.venv` or `__pycache__`
- [ ] `log.txt` has every turn

### Phase 7: INTERVIEW (rested, ~2 h before the interview closes)
See §6. Submit early enough to leave a buffer. Never start the interview in the last hour.

---

## 4. How to study the Excel sheets by hand

The sample file is the **answer key in miniature**. The winners study it; in October I never opened it.

**Opening it safely**
1. Excel → **Data → From Text/CSV** (don't double-click the file). Set columns like IDs to **Text** so that `007` stays `007` and dates don't get changed.
2. **Never save the CSV back from Excel.** Excel silently changes dates, quotes and number formats. Save the workbook as `study.xlsx` instead.
3. **View → Freeze Panes → Freeze Top Row**, then **Data → Filter**.
4. Long text or JSON columns: select the column → **Wrap Text**, and widen it.

**What to do with it (45 min)**
1. **Count the labels:** filter each output column and note how many rows have each value. *(e.g. "60% COMPLETE, 30% INCOMPLETE, 10% NOT_APPLICABLE".)* That tells me what a "lazy" baseline would score.
2. **Read 3 rows per label,** and for each write one line: *"It's X because…"*. Patterns appear quickly.
3. **Find the weird rows:** the ones where the answer surprised me. Those are the traps the hidden test set will be full of.
4. **Copy the justification style:** how long, which IDs it cites, what tone. The output judge compares against this.
5. **Make a `traps.md`** list from what I saw. Give it to the AI in the design phase.

**Excel tricks that help:** `=COUNTIF(C:C,"notify")` counts a label; a **PivotTable** (Insert → PivotTable) shows label × category; **conditional formatting** highlights duplicates; `=LEN(F2)` measures justification length.

---

## 5. What each deliverable must show

### Code zip (30)
- **Clear modules with honest names:** `load.py`, `extract.py` (LLM), `rules.py`, `validate.py`, `evaluate.py`, `main.py`. Avoid `utils.py`, `final2.py`, `helper.py`.
- **Prompts as files or constants,** with a fixed label set, *"return JSON"*, evidence rules and *"if information is missing, say so"*.
- **Robustness:** validate before and after every LLM call, retry malformed JSON, fall back to rules, **log and flag instead of guessing,** cache LLM answers to disk (cheap reruns, same results).
- **No hard-coded paths or secrets,** no dataset-specific tricks (e.g. matching on one sample's exact timestamp).
- **README:** setup, `.env.example`, one run command, the expected output, the evaluation numbers, the known limitations.

### Output CSV (30)
- Accuracy and the exact format. **Justifications must be specific** (cite IDs, dates, files). Generic ones are capped at about 70%.
- Safety cases (scams, prompt injection, "don't delete me" requests) must be handled cautiously.

### Chat transcript (10)
The judge reads **my prompts**. What scores well:
- Me stating the problem, the constraints and the **decision with a reason**
- Naming exact files, functions, schemas and labels
- *"Show me the numbers"*, *"show me the row that proves it"*, rejecting a wrong suggestion
- Raising edge cases and safety issues myself

What scores badly: *"do this while I'm away"*, *"narrate it to me"*, off-topic tangents, asking to make the log "look professional".

### AI interview (30)
See §6.

---

## 6. The interview: how to score 25+/30

**Format:** 30 minutes, voice, an AI judge. The probe order is usually: pitch → architecture (and retrieval, if any) → safety → implementation → evaluation → monitoring → what's novel.

**The answer formula (60–90 seconds each; never one-liners):**
> **Answer directly → one concrete detail (a file, a number, a row) → the trade-off or limitation → stop.**

Example: *"How is AI used in your agent?"*
> "The LLM reads the parts that need interpretation: the free-text request and the screenshots. It returns JSON with a fixed set of labels. Everything that needs proof, like the policy table, the step ordering and the dates, is plain Python, because rules there are exact and testable. For example, in case 14 the LLM tagged the request as a deletion, and the rules then found the backup copy. The weakness is that if the LLM mislabels the intent, the rules can't recover, so I added a validator that flags low-confidence rows instead of guessing."

**Prepare these 8 answers out loud, twice each, recorded on the phone:**
1. The problem and my solution in one minute (problem → what I built → how → **result as a number**).
2. How AI is used *inside* the agent, and how I used AI *to build* it. Why doesn't the LLM decide everything?
3. Walk through one case from start to finish.
4. How I evaluated it: numbers, what failed, what I changed (from `iterations.md`).
5. Where it breaks; the limitations.
6. Cost and token control.
7. Which decisions were **mine**.
8. How I'd run it in production, and what I'd add with another week.

**Rules:** it's fine to say AI wrote code ("I directed it and reviewed it"). Never bluff. *"I didn't test that; I'd check it by…"* earns honesty points. **No "we trained the LLM"**: we *prompted* it.

---

## 7. A standard rules file (playbook.md): can I use one?

**What the official pages say:** any AI tool is allowed. The rules don't mention personal notes, skills or a `CLAUDE.md` of your own. Several community "Orchestrate skill" kits exist on GitHub, so people clearly do this, but they're unofficial.

**Safe way to do it:**
1. **Ask the organisers before the contest** (save the reply):
   > "Hi! For the December Orchestrate, may participants use their own prepared notes (a checklist, prompt templates and method notes, no code) and share them with their AI assistant during the contest? They'd be visible in our submitted agent trace."
2. If yes: paste it **openly in the first message** of the contest session, so it's on record. **Notes only, no pre-written solution code.**
3. The official `AGENTS.md` always wins over my notes. Don't edit it.
4. Never use other participants' code or solutions.

**A ready-to-use template** (keep it under ~60 lines; it's re-read every turn, so short = cheap):

```markdown
# My contest rules (personal notes, shared openly)
## Working style
- I make the decisions. Before any code, propose 3 designs with trade-offs and wait for my choice.
- One component per step. After each step, run the scorer on the sample file and show the numbers.
- Never claim a result without showing the command and its output.
- If you disagree with me, say so with evidence.
## Design principles
- LLM only for interpretation (free text, images, intent); return strict JSON with fixed labels.
- Deterministic Python for rules, dates, maths, ordering and output format.
- Validate before and after every LLM call; retry malformed JSON once; then flag, don't guess.
- Cache LLM responses to disk keyed by row ID. Temperature 0.
- No hard-coded paths, secrets or dataset-specific hacks.
## Output checklist
- Row count and ROW ORDER exactly as in the input file.
- Exact columns and labels; justifications cite IDs/dates/files.
## Token rules
- Don't print whole CSVs; use head, counts and filters.
- Show diffs, not whole files. Keep replies short unless I ask.
```

---

## 8. Which models to use

| Job | Recommendation | Why |
|---|---|---|
| **Main builder** | **Claude Code with Claude Opus 5.5** | Strongest at long, multi-file agentic work; 44% of the first edition's top 50 used Claude Code |
| **Routine edits, small fixes** | Switch to **Sonnet 5.5** (`/model`) | Much cheaper on usage limits, plenty good for small edits |
| **Independent reviewer** | **Codex CLI** with OpenAI's current top coding model | A different model family catches different mistakes, and "orchestrating" two tools suits the contest |
| **Inside the agent (runtime API calls)** | **Haiku 5.5 or Sonnet 5.5** for text classification; Sonnet/Opus only for hard image or reasoning steps | Hundreds of rows × one call each adds up. A cheap, fast model plus strong rules usually beats an expensive model doing everything |

Benchmark rankings change monthly and online comparisons often disagree with each other, so pick the tool I'm fluent in. **Behaviour beats the model.**

---

## 9. Token optimisation (getting the best results from fewer tokens)

### In Claude Code during the contest
1. **One session = one job.** Use `/clear` when switching to an unrelated task; first ask Claude to write a 10-line `handoff.md` (goal, files, current score, next step).
2. **`/compact` at about 60% full,** not at 95%. Check with `/context`; see spend with `/usage`.
3. **Point, don't paste:** refer to files with `@dataset/sample.csv` instead of pasting their contents. Never paste a whole CSV; ask for `head`, counts or one row.
4. **Ask for diffs and short answers:** *"Edit only `rules.py`; don't reprint the file."*
5. **Plan first** (plan mode) for big changes: one cheap planning turn saves many expensive wrong-code turns.
6. **Keep `CLAUDE.md` or the playbook short.** It's re-sent with every message.
7. **Use subagents for wide searches** ("find where X is used"): the search noise stays out of the main chat.
8. **Screenshots cost a lot.** Paste error *text* instead of a picture when you can; crop images to the part that matters.

### In the agent I build (runtime cost)
- **Rules first, LLM only where needed:** skip the LLM call when the rules already know the answer.
- **Cache** every LLM answer to a JSON file keyed by row ID, so reruns cost nothing and give the same answer.
- **Small model by default,** escalating to a bigger one only for low-confidence rows.
- **Short, fixed prompts + strict JSON output** (no long explanations from the model).
- **Prompt caching:** put the long, unchanging instructions first, so the API can reuse them cheaply.
- Write the token and cost numbers into the README: judges ask about cost.

### In my daily learning chats (memory + tokens)
- **Fresh chat per topic,** and start with *"read HANDOFF.md"* rather than re-explaining.
- The **memory files** carry my preferences between sessions; I don't need to repeat them.
- **Paste text, not screenshots,** for code and errors; one screenshot can cost as much as hundreds of lines of text.
- **Ask exactly:** *"Review line 12 of day08.py"* beats *"look at my code"*.
- Long chats get summarised and lose detail, so **write important decisions into a file** (progress.md, a plan) and let the chat be disposable.

---

## 10. RL Gym Hackathon: later, not now
- Live **5–18 Dec 2026**; applications closed 30 Nov. Not entered this time, by choice.
- **What it is:** building practice arenas for AI. A **task** + an **environment** + an automatic **checker (verifier)** that catches answers which only *look* right.
- **The overlap with Orchestrate:** both reward **good evaluation**. Every scorer and validator I build for Orchestrate is practice for RL gyms.
- **Target:** the 2027 edition, after Gymnasium and PPO in my roadmap. Bring a small gym of my own as the portfolio project.

---

## 11. The ladder to rank 1

| Edition | Target | Main focus |
|---|---|---|
| **Dec 2026** | **80+**, top 5% | Drive the AI myself; sleep; interview practice; pre-submit checklist |
| Early 2027 | 85+, top 1% / a medal | Better code structure; image and PDF handling; three mock interviews |
| Mid 2027 | **88+, top 3** | Own scorer and validator templates ready; polished interview stories; fluent in Python by then |

**Scoring targets vs October:**

| Part | Oct | Dec target | Rank-1 level |
|---|---|---|---|
| Output | 28.5 | 27+ | 28–29 |
| Code | 14.7 | 22+ | 25+ |
| Interview | 8.7 | 22+ | 26+ |
| Transcript | 3.7 | 8+ | 9+ |
| **Total** | **55.6** | **80+** | **88+** |

---

### Sources
- HackerRank Help Center: *HackerRank Orchestrate* (scoring, timeline, prizes): help.hackerrank.com/articles/3728112689-hackerrank-orchestrate
- HackerRank Blog: *Behind the Scenes of HackerRank Orchestrate* (judging sub-weights, tie-breaks)
- HackerRank Blog: *Getting better at Orchestrate* (code, prompts, transcript, interview advice)
- Past problems: github.com/interviewstreet/hackerrank-orchestrate-{may26,june26,august26,september26,october26}
- N. Deb Barma, *HackerRank Orchestrate October 2026: My Learnings* (Medium): zip testing, "route first, fail loudly"
- My October post-mortem (private notes)
