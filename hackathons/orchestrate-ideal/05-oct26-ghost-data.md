# Orchestrate October 2026: Ghost Data Still Exists
*The ideal contest, replayed: the problem in plain words, the repo, the traps, the exact chat script, the output, the interview. This is the edition I entered (55.6, rank 1,134 of 4,090), so each phase also notes what I did differently.*
Repo: `github.com/interviewstreet/hackerrank-orchestrate-october26` · Read [00-ai-workflow-models.md](00-ai-workflow-models.md) first.

---

## 1. The problem in plain words
A customer asked a shop to **delete all their data**. The dashboard said **"Complete"**. But copies were still hiding in backups, search indexes, support attachments, analytics exports and logs, and a **sync job even re-created** the deleted profile. When the person later tried to sign up again: *"This email is already registered."*

For each of **518 deletion requests**, your agent must audit the evidence and say:
- `COMPLETE`: truly gone. Output the **verification checks** that prove it, each citing evidence.
- `INCOMPLETE`: data remains. Output **findings → remediation steps → verification checks**, in a strict order.
- `NOT_APPLICABLE`: the person didn't actually ask for deletion. Output `[]`.

Hard parts: **people change emails and phones** (so you must link old and new identities), some records **must be kept** (legal hold, security logs, backups with restore blocked) and some only **redacted or anonymised**, and you may only use evidence **at or before `audit_at`**.

**In one line:** *a forensic auditor that proves whether deleted data is really gone, and writes the clean-up plan.*

---

## 2. What's in the repo

| File | Rows | What it tells you |
|---|---|---|
| `dataset/deletion_requests.csv` | **518** | Cases: email, request time, *claimed* status, audit time, free-text request |
| `dataset/sample_deletion_requests.csv` + `sample_output.csv` | **32 + 32** | Cases **with correct answers**: the most useful files in the contest |
| `dataset/output.csv` | 0 | Empty template: `case_id, deletion_status, steps_json` |
| `dataset/user_identities.csv` | 850 | Current identities (name, email, phone, email hash) |
| `dataset/user_audit_log.csv` | 306 | **Historical identity changes** (old → new email/phone) |
| `dataset/system_activity.csv` | 4,011 | Deletes, syncs, exports, backups, restores, indexing, with *reported* results (claims, not proof) |
| `dataset/deletion_rules.csv` | 15 | The policy: DELETE / REDACT / ANONYMIZE / RETAIN per data category |
| `dataset/evidence_files.csv` → `dataset/evidence/` | 94 | 28 JSON records, 26 logs, 24 SQL snapshots, 11 PNGs, 4 PDFs |
| `agent_trace_instructions.md` | — | How to export and upload the agent trace after the interview |

---

## 3. How to find the real problem (first 60 minutes)

**What the sample teaches:**
- `deletion_status`: 22 INCOMPLETE, 10 COMPLETE (and none NOT_APPLICABLE in the sample, but the hidden set has some).
- **case_01 (COMPLETE):** one step: `VERIFICATION · VERIFY_RECORD_ABSENT · account_service · account_001 · ABSENT · evidence_54`.
- **case_05 (INCOMPLETE):** the request says *"I deleted this account… but the same email address is still recognized."* Answer:
  1. `FINDING · REPORT_REMAINING_RECORD · account_service · account_005 · PRESENT · evidence_54`
  2. `REMEDIATION · DELETE_RECORD · … · ABSENT · ""` (empty evidence)
  3. `VERIFICATION · VERIFY_RECORD_ABSENT · … · ABSENT · ""`
- So: **findings cite evidence; future remediation and verification in INCOMPLETE cases use an empty `evidence_id`.**

**The trap list:**
1. **Row order: "sorted by case_id"** means the input file's numeric order (`case_33`, `case_34`… `case_100`…), **not text order** (`case_100` before `case_33`). *This cost me 20 points until the rescoring.*
2. Exactly **518 rows**.
3. **Step order:** FINDING → REMEDIATION → VERIFICATION; within a phase, the operation order of the table, then `system_id`, then `resource_id` ascending. `step_no` 1..n.
4. **Only evidence at or before `audit_at`.**
5. `reported_status` and `reported_result` are **claims**: verify them against the evidence.
6. **Identity resolution:** the request email may be old; follow `user_audit_log` to find every identifier.
7. **Active sync/import/restore paths** make a case INCOMPLETE even if the records look gone.
8. **NOT_APPLICABLE** when the request text isn't a deletion request (e.g. "update my address", "don't delete").
9. Tombstones: keep `user_id`, **redact** name/email/phone/hash.
10. Required: `evaluation/evaluation_report.md` (status, step, field and sequence accuracy; **3+ custom cases**; failures + fixes) and `evaluation/usage_report.md`.

---

## 4. Studying the sample by hand (60 min: I skipped this in October)
1. Open `sample_output.csv` in Excel. Add a column `=LEN(C2)` and sort: short = COMPLETE with few steps; long = complex INCOMPLETE.
2. Paste 3 `steps_json` values into VS Code (format them as JSON) and write in plain words what each step says.
3. For case_05: find `evidence_54` in `evidence_files.csv`, open the file, find `account_005`. *That's the whole investigation in miniature.*
4. For one long case: list every `system_id` and match each to a row in `deletion_rules.csv`. Why REDACT here, ANONYMIZE there?
5. Write `traps.md`.

---

## 5. The ideal design
```
case ─► intent (LLM, JSON): is this a deletion request? (else NOT_APPLICABLE, [])
     ─► identity resolver (Python): email → user_id → all historical emails/phones/hashes
     ─► evidence reader: JSON/SQL/logs parsed by code; PDFs/PNGs read by a vision LLM → JSON facts
     ─► state at audit_at (Python): per resource, the latest evidence ≤ audit_at
     ─► policy (Python): deletion_rules → required treatment; active flows/restore risks
     ─► step builder (Python): findings/remediation/verification, sorted by the rules
     ─► validate (518 rows, numeric order, JSON parses, step_no 1..n) ─► output.csv
```

---

## 6. The ideal chat script (vs what I actually did)
> 🟣 Opus 5.5 · 🔵 Sonnet 5.5 · 🟢 Codex · ✍️ = what I type · 💬 = a good outcome · ❌ = what I did in October

**Phase 1: Understand (18:00–19:00)** ❌ *I started 3.5 h late, and my first prompt was "work on this while I do something else."*

**P1** 🟣 ✍️
```text
I've read problem_statement.md and hand-traced case_01 and case_05 from sample_output.csv.
My understanding: for 518 cases, decide COMPLETE / INCOMPLETE / NOT_APPLICABLE and produce
ordered steps_json. COMPLETE = only verification steps with evidence IDs; INCOMPLETE =
findings (with evidence) + remediation + verification (empty evidence); NOT_APPLICABLE = [].
Only evidence at or before audit_at. Reported statuses are claims.
Traps: numeric case order (case_33 first), 518 rows, the step sort rule, identity changes,
active sync/restore paths, tombstone redaction, NOT_APPLICABLE requests.
Confirm or correct. Then show me the evidence file types and counts.
```
**P2** 🟣 ✍️ `Explain deletion_rules.csv in plain words, one line per rule, with one sample case that uses it.`

**Phase 2: Design** ❌ *Claude designed and built v1 alone in 36 minutes; I made no decisions.*

**P3** 🟣 ✍️ `3 designs: (A) LLM reads all evidence per case and writes steps_json; (B) code parses structured evidence, an LLM reads only PDFs/PNGs and request intent, Python applies rules and builds steps; (C) B plus an LLM reviewer for low-confidence cases. Trade-offs, no code.`
**P4** 🟢 Codex ✍️ `Which of these designs [paste] breaks which rule in problem_statement.md? Don't edit files.`
**P5** 🟣 ✍️ `I choose B. Reason: the ordering and policy rules are exact, and the LLM is needed only where the input is unstructured (PDFs, screenshots, free-text intent). Step 1: evaluate.py with status accuracy, step precision/recall, field accuracy and sequence accuracy on the 32 samples.`

**Phase 3: Build**

**P6** 🔵 ✍️ `Add identity.py: from the request email, find user_id and every historical identifier via user_audit_log, using only changes at or before audit_at. Print it for 3 samples.`
**P7** 🟣 ✍️ `Add evidence.py: parse JSON/SQL/log files with code; PDFs and PNGs go to claude-sonnet-5-5 vision and return JSON {system_id, resource_id, identifiers_present[], captured_at}. Cache by file_id. Show the 11 PNG results.`
**P8** 🟣 ✍️ `Add state.py + policy.py: the latest state per resource at audit_at; apply deletion_rules; detect active sync/import/restore flows from system_activity. Then steps.py with the exact sort rule. Score on the 32 samples.`
💬 *"status 30/32, step F1 0.91, sequence 27/32"* (illustrative)
**P9** 🟣 ✍️ `Show the 2 status misses and the 5 sequence misses. Which rule did we break?`
**P10** 🟣 ✍️ `You said 4 steps are impossible to verify. Show me the exact rows that prove it.` ✅ *(the best moment of my real October transcript; keep doing this)*
**P11** 🟣 ✍️ `Teach-back: "a case is COMPLETE only if every copy got its treatment, no active flow can recreate it, retained records hold only permitted identifiers, and required records still exist." Correct me.`
**P12** 🔵 ✍️ `Add intent.py: claude-haiku-5-5 classifies request_text as deletion / not deletion / unclear, with a quote. Unclear goes to a rule fallback.`

**Phase 4: Review** ❌ *I asked for the chat to be made to "look professional" instead.*

**P13** 🟢 Codex ✍️ `Audit output.csv: 518 rows; order equals deletion_requests.csv; steps_json parses; step_no 1..n; phase order; allowed operation/state pairs; COMPLETE has only VERIFICATION with evidence; INCOMPLETE remediation/verification have empty evidence; NOT_APPLICABLE is []. Row IDs. Don't edit files.`
**P14** 🟣 ✍️ `Accept all; fix; re-run evaluate.py and the validator.`

**Sleep 01:00–07:00** ❌ *I submitted at 02:40 with 16 hours unused, and did the interview at 3 AM.*

**Phase 5: Deliver**

**P15** 🟣 ✍️ `3 custom cases: an email changed before the request; a re-sync after deletion; a request saying "please don't delete, just update my phone". Add them to evaluation.`
**P16** 🔵 ✍️ `Write evaluation_report.md (status/step/field/sequence accuracy, custom cases, failures + fixes from iterations.md) and usage_report.md from the real run counts.`
**P17** 🟣 ✍️ `Pre-submit: compare the first 5 IDs of output.csv with deletion_requests.csv; 518 rows; clean-folder run of code.zip from the README.`

---

## 7. The output: what a top answer looks like
**Columns:** `case_id, deletion_status, steps_json`

```csv
case_01,COMPLETE,"[{""step_no"":1,""phase"":""VERIFICATION"",""system_id"":""account_service"",""resource_id"":""account_001"",""operation"":""VERIFY_RECORD_ABSENT"",""state"":""ABSENT"",""evidence_id"":""evidence_54""}]"
case_05,INCOMPLETE,"[{""step_no"":1,""phase"":""FINDING"",…""operation"":""REPORT_REMAINING_RECORD"",""state"":""PRESENT"",""evidence_id"":""evidence_54""},{""step_no"":2,""phase"":""REMEDIATION"",…""DELETE_RECORD"",""state"":""ABSENT"",""evidence_id"":""""},{""step_no"":3,""phase"":""VERIFICATION"",…""VERIFY_RECORD_ABSENT"",""state"":""ABSENT"",""evidence_id"":""""}]"
case_000,NOT_APPLICABLE,[]
```
Real sample rows (the third row is the statement's own example). In October my output scored **28.5/30** once the row order was right: the *output* was never the problem.

---

## 8. Code zip contents (ideal)
```
code/
  main.py  intent.py  identity.py  evidence.py  state.py  policy.py  steps.py  validate.py
  prompts/intent.txt  prompts/evidence_vision.txt
  evaluation/main.py  evaluation/evaluation_report.md  evaluation/usage_report.md
  evaluation/custom_cases/
  README.md  requirements.txt  .env.example
```
*October's code scored 14.7/30. Likely reasons (my inference): AI only at the edges, and some dataset-specific tricks (like a timestamp "seconds fingerprint"). Keep every rule general and explainable.*

---

## 9. Interview: likely questions + strong answers
*(October: Q1 6/10 with no structure and no number; Q2 4/10, where I said "we have to train the LLMs", which is wrong.)*
1. **"Explain your solution in a minute."** → "Deletion dashboards say 'complete' when data still exists. My agent resolves every identity the user ever had, reads the evidence as of the audit time, applies the 15 policy rules, and writes ordered findings, fixes and checks. On the 32 samples: status X/32, step F1 Y."
2. **"How is AI used?"** → "Where interpretation is needed: deciding if the free-text request is really a deletion request, and reading PDFs and screenshots into structured facts. Where proof is needed (policy, ordering, dates) it's Python. **We prompted models with structured outputs; we didn't train anything.**"
3. **"Why trust evidence over `reported_status`?"** → "The statement calls reported results claims. A sync job can recreate data after a 'successful' delete; only evidence at audit time shows the real state."
4. **"Walk through case_05."** → *(the 3 steps above, in your words)*.
5. **"Limitations?"** → "Vision extraction from screenshots can misread an ID; I cache and spot-checked all 11 PNGs. Unclear intents fall back to rules, which may be conservative."

---

## 10. Score-max checklist
- [ ] 518 rows; **numeric input order** (first 5 IDs match the input)
- [ ] JSON parses; step_no 1..n; phase and operation order; system/resource ascending
- [ ] COMPLETE = verification only, all with evidence; INCOMPLETE remediation/verification evidence empty; NOT_APPLICABLE = []
- [ ] Evidence ≤ audit_at; identities resolved through the audit log
- [ ] evaluation_report (4 metrics, 3+ custom cases, failures + fixes) + usage_report
- [ ] Start on time, sleep, interview rested, both mocks done
