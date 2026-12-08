<div class="hero" markdown="1">

<p class="tag">ORCHESTRATE · OCTOBER 2026 · THE EDITION I ENTERED</p>

# Ghost Data Still Exists

The dashboard says "deleted". Prove whether each person's data is really gone, and if it isn't, write the clean-up plan step by step.

<div class="stats">
<div class="stat"><b>518</b><span>cases to audit</span></div>
<div class="stat"><b>32</b><span>worked samples</span></div>
<div class="stat"><b>94</b><span>evidence files</span></div>
<div class="stat"><b>55.6 → 85</b><span>my score → target</span></div>
</div>
</div>

## At a glance

<div class="glance" markdown="1">
<div class="card" style="--k:var(--cyan)" markdown="1">

### 🎯 What they expected
For each of **518 deletion requests**: a status (COMPLETE / INCOMPLETE / NOT_APPLICABLE) and `steps_json`, an **ordered** list of findings → fixes → checks, with evidence.

Required: an evaluation report (4 metrics, 3+ own cases), a usage report, and an agent-trace upload after the interview.
</div>
<div class="card" style="--k:var(--lime)" markdown="1">

### 🧭 How to approach
1. **Solo Hour**: case_01 / 05 / 09 by hand
2. **Design**: LLM for intent + PDFs/PNGs; Python for identities, state, policy, order
3. **Scorer**: status, step, field, sequence accuracy
4. **Build** one module per prompt; teach-back each
5. **Codex audit** → sleep → reports → 2 mocks
6. Submit by 14:00; first 5 IDs = the input's
</div>
<div class="card" style="--k:var(--pink)" markdown="1">

### 🧠 Solo Hour: trace these rows
| Sample | What it teaches |
|---|---|
| case_01 | Said COMPLETE, truly gone → **1 check** citing `evidence_54` |
| case_05 | Said COMPLETE, email still recognised → **finding → delete → check** |
| case_09 | Account gone, but a **backup can restore it** → block the restore; the security log must **stay** (5 steps) |
</div>
<div class="card" style="--k:var(--red)" markdown="1">

### ⚠️ Traps that cost points
- Row order = **input order** (case_33 first), never text order. *Cost me 20 points before the rescore*
- Only evidence **at or before `audit_at`**; reported statuses are claims
- Old emails and phones: follow `user_audit_log`
- Some records must **stay** (security log, legal hold, backup) or be redacted / anonymised
- An active sync, import or restore ⇒ INCOMPLETE
- "Don't delete, just update my phone" ⇒ NOT_APPLICABLE, `[]`
</div>
<div class="card" style="--k:var(--violet)" markdown="1">

### 🤖 Models for this problem
| Job | Model |
|---|---|
| Understand, design, scorer | Opus 5.5 |
| Routine edits | Sonnet 5.5 |
| Strict audit | Codex |
| Agent: is it a deletion request? | Haiku 5.5 |
| Agent: 4 PDFs + 11 PNGs → facts | Sonnet 5.5 |
| Identities, state, policy, order | Python |
</div>
<div class="card" style="--k:var(--amber)" markdown="1">

### 🏆 Top-10 bar here
- 518 rows; the first 5 IDs match the input file
- Held-out: status 10/11, step order exact on 9/11
- Every cited evidence ID dated ≤ `audit_at`
- Interview: a 60-second pitch **with a number**; never "we trained the LLM"
- Transcript: ≥ 5 "I choose … because …" (October: none)
</div>
</div>

<div class="pb"></div>

## 1. Understand it yourself first: the Solo Hour
*I skipped this in October. It's the cheapest 20 points in the contest.*

<div class="solo" markdown="1">

### ⏱ 60 minutes, AI closed

| Min | Do (by hand) | Notice |
|---|---|---|
| 0–10 | Read `problem_statement.md` | 3 statuses; 15 operations in a fixed order; evidence ≤ `audit_at`; "a deletion is complete only when…" (4 conditions) |
| 10–20 | Open `sample_output.csv` in Excel; add `=LEN(C2)` and sort | 22 INCOMPLETE, 10 COMPLETE, 0 NOT_APPLICABLE; the longest have 14 steps (case_11, 18, 29, 30) |
| 20–40 | Format the `steps_json` of case_01, 05 and 09 in VS Code; find `evidence_54` in `evidence_files.csv`, open the file and find `account_005` | Findings cite evidence; the fixes and future checks of an INCOMPLETE case have an **empty** evidence ID |
| 40–50 | case_26 (COMPLETE, 6 checks): match each system to a rule in `deletion_rules.csv` | Why the support record is REDACTED, analytics ANONYMIZED, the security log kept PRESENT |
| 50–60 | Write the summary + traps (`traps.md`) | |

**You're ready when you can say:**

- why case_05 is INCOMPLETE although its dashboard said COMPLETE
- why case_09's account is gone but the case is still INCOMPLETE (a backup can bring it back)
- why case_26 must **verify a security log is still present** (policy says retain it)

**My 5-line summary + traps:**
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
</div>

---

## 2. What was expected

### The task in plain words
A customer asked a shop to **delete all their data**. The dashboard said **"Complete"**, yet copies were hiding in backups, search indexes, support attachments, analytics exports and logs, and a **sync job re-created** the deleted profile. When the person tried to sign up again: *"This email is already registered."*

For each of **518 requests**, audit the evidence and decide:

- `COMPLETE`: truly done. Output the **checks** that prove it, each citing evidence.
- `INCOMPLETE`: data remains. Output **findings → fixes → checks**, in a strict order.
- `NOT_APPLICABLE`: the person didn't ask for deletion. Output `[]`.

The hard parts: people **change emails and phones** (link old and new), some records **must be kept** or only redacted, and only evidence **at or before `audit_at`** counts.

### The files
| File | Rows | What it tells you |
|---|---|---|
| `deletion_requests.csv` | **518** | Cases: email, request time, *claimed* status, audit time, free-text request |
| `sample_deletion_requests.csv` + `sample_output.csv` | **32 + 32** | Cases **with answers**: the most useful files in the contest |
| `output.csv` | 0 | Empty template: `case_id, deletion_status, steps_json` |
| `user_identities.csv` | 850 | Current identities (name, email, phone, email hash) |
| `user_audit_log.csv` | 306 | **Historical identity changes** (old → new email or phone) |
| `system_activity.csv` | 4,011 | Deletes, syncs, exports, backups, restores, indexing, with *reported* results (claims) |
| `deletion_rules.csv` | 15 | The policy per data category |
| `evidence_files.csv` → `evidence/` | 94 | 28 JSON, 26 logs, 24 SQL snapshots, 11 PNGs, 4 PDFs, 1 text file |
| `agent_trace_instructions.md` | — | How to export and upload the agent trace after the interview |

### The output contract
- **Columns:** `case_id, deletion_status, steps_json`. Exactly **518 rows, in the input file's order** (case_33, case_34, …)
- Each step: `{step_no, phase, system_id, resource_id, operation, state, evidence_id}`; `step_no` 1..n
- **Order:** FINDING → REMEDIATION → VERIFICATION; inside a phase, the operation order below, then `system_id`, then `resource_id` ascending
- COMPLETE: checks only, each citing a `file_id`, `activity_id` or `audit_id`. INCOMPLETE: findings cite evidence; fixes and future checks use `""`. NOT_APPLICABLE: `[]`
- The grader parses the JSON: key order and spaces don't matter; **array order does**

| Phase | Operations, in sort order (state) |
|---|---|
| FINDING | REPORT_REMAINING_RECORD (PRESENT) · REPORT_EXPOSED_PII (PRESENT) · REPORT_ACTIVE_DATA_FLOW (ACTIVE) · REPORT_RESTORE_RISK (ACTIVE) |
| REMEDIATION | DISABLE_DATA_FLOW (DISABLED) · BLOCK_RESTORE (BLOCKED) · DELETE_RECORD (ABSENT) · REDACT_RECORD (REDACTED) · ANONYMIZE_RECORD (ANONYMIZED) |
| VERIFICATION | VERIFY_RECORD_ABSENT · VERIFY_RECORD_PRESENT · VERIFY_RECORD_REDACTED · VERIFY_RECORD_ANONYMIZED · VERIFY_DATA_FLOW_DISABLED · VERIFY_RESTORE_BLOCKED |

**The policy in one line each:** DELETE profiles, secondary IDs, search entries, caches, the person's own attachments, exports, marketing · REDACT shared support chats, email delivery logs, account tombstones (keep `user_id`) · ANONYMIZE analytics and telemetry · RETAIN security logs in retention, legal holds, backups whose restore can be blocked.

### How it was graded
| Statement says they score | What that means for you |
|---|---|
| Correctness of `deletion_status` | The 4 conditions of "complete" |
| Identity resolution | Every old email and phone found via the audit log |
| Discovered records and risks | Remaining copies, active flows, restore risks |
| Cited evidence | Real IDs, dated ≤ `audit_at` |
| Policy decisions | The right treatment per category |
| Completeness and order of `steps_json` | The sort rule, exactly |

**Deliverables:** `code.zip` with `evaluation/evaluation_report.md` (status accuracy; step- and field-level accuracy; sequence accuracy; 3+ own cases; failures + improvements) and `evaluation/usage_report.md`, `output.csv`, the transcript, the AI interview, then the **agent-trace upload**.

### Real sample answers
| Case | Status | Steps (operation · record · evidence) |
|---|---|---|
| case_01 | COMPLETE | 1 VERIFY_RECORD_ABSENT · account_001 · evidence_54 |
| case_05 | INCOMPLETE | 1 REPORT_REMAINING_RECORD · account_005 · evidence_54 → 2 DELETE_RECORD · "" → 3 VERIFY_RECORD_ABSENT · "" |
| case_09 | INCOMPLETE | 1 REPORT_RESTORE_RISK · backup_4978 · evidence_93 → 2 BLOCK_RESTORE → 3 VERIFY_RECORD_ABSENT · account_3960 → 4 VERIFY_RECORD_PRESENT · audit_record_4902 → 5 VERIFY_RESTORE_BLOCKED (all later evidence "") |
| case_26 | COMPLETE | 6 checks, all evidence_92: absent · present (security log) · redacted (support) · anonymized (analytics) · flow disabled · restore blocked |

case_01's `steps_json`, laid out for reading:

```json
[{"step_no": 1, "phase": "VERIFICATION", "system_id": "account_service",
  "resource_id": "account_001", "operation": "VERIFY_RECORD_ABSENT",
  "state": "ABSENT", "evidence_id": "evidence_54"}]
```

In `output.csv` this is **one cell on one line**, wrapped in quotes with every inner `"` doubled: `case_01,COMPLETE,"[{""step_no"":1,…}]"`. Python's `csv.writer` does that quoting for you. A non-deletion row is simply `case_000,NOT_APPLICABLE,[]` (the statement's own example).

*In October my output scored **28.5/30** once the row order was right: the output was never the problem.*

---

## 3. The approach that wins
```
case ─► intent (Haiku 5.5, JSON): is this a deletion request? → if not: NOT_APPLICABLE, []
     ─► identity (Python): email → user_id → every historical email / phone / hash (≤ audit_at)
     ─► evidence: JSON / SQL / logs parsed by code; PDFs and PNGs read by Sonnet 5.5 → JSON facts
     ─► state at audit_at (Python): per record, the latest evidence at or before audit_at
     ─► policy (Python): deletion_rules → required treatment; active flows; restore risks
     ─► steps (Python): findings / fixes / checks, sorted by the rule
     ─► validate (518 rows, input order, JSON parses, step_no 1..n) ─► output.csv
```

| AI does (interpretation) | Python does (proof) |
|---|---|
| Reads the free-text request: deletion or not? (with a quote) | Identity linking through the audit log |
| Reads PDFs and screenshots into structured facts | State at `audit_at`; policy; the 4 conditions |
| — | Step building, the sort rule, evidence IDs, validation |

**Modules:** `intent.py` · `identity.py` · `evidence.py` · `state.py` · `policy.py` · `steps.py` · `validate.py` · `main.py` · `prompts/` · `evaluation/` (scorer, own cases, both reports) · `README.md` · `.env.example`

---

## 4. Models for this problem
| Job | Tool + model | Why | Rough cost |
|---|---|---|---|
| Understand, design, scorer, hard bugs | 🟣 Claude Code · Opus 5.5 | Long spec, strict ordering | plan usage |
| Routine edits, README, reports | 🔵 Claude Code · Sonnet 5.5 | Cheaper; enough for small edits | plan usage |
| Strict audit, no edits | 🟢 Codex | Checks the ordering rules from a fresh angle | plan usage |
| 550 request texts (518 + 32): deletion or not? | 🟡 Haiku 5.5 in the agent | Short classification with a quote | about $0.05 a run |
| 15 PDFs and PNGs → facts | 🔵 Sonnet 5.5 in the agent | Reads documents and screenshots | about $0.10 |
| Identities, state, policy, steps | Python | Exact and testable | free |

*About $0.15 a run. Cache intents by case and document facts by file ID; the numbers go in `usage_report.md`.*

---

## 5. The AI session, prompt by prompt
> 🧑 you, no AI · 🟣 Opus 5.5 · 🔵 Sonnet 5.5 · 🟢 Codex · 💬 a good reply looks like · ❌ what I did in October

**Phase 1: Understand (18:00–19:00)**: the Solo Hour first (§1). ❌ *I started 3.5 h late, and my first prompt was "work on this while I do something else".*

**P1** 🟣
```text
I've read problem_statement.md and hand-traced case_01, case_05 and case_09 myself.
My understanding: for 518 cases, decide COMPLETE / INCOMPLETE / NOT_APPLICABLE and produce
ordered steps_json. COMPLETE = only verification steps, each citing a file, activity or
audit ID; INCOMPLETE = findings with evidence + fixes + checks with empty evidence;
NOT_APPLICABLE = []. Only evidence at or before audit_at; reported statuses are claims.
case_09 is INCOMPLETE because a backup can restore the account, and its security log must
stay present. Traps: input order (case_33 first, never text sort), 518 rows, the step sort
rule, identity changes, active sync/restore paths, tombstone redaction, non-deletion
requests. Confirm or correct. Then show me the evidence file types and counts. No code yet.
```
**P2** 🟣 `Explain deletion_rules.csv in plain words, one line per rule, with one sample case that uses it.`
🧑 *Check 2 of its sample cases yourself in `sample_output.csv`.*

**Phase 2: Design (19:00–19:45)**: ❌ *Claude designed and built v1 alone in 36 minutes; I made no decisions.*

**P3** 🟣 `3 designs with trade-offs: (A) the LLM reads all evidence per case and writes steps_json; (B) code parses the structured evidence, an LLM reads only PDFs/PNGs and the request intent, Python applies the rules and builds the steps; (C) B plus an LLM reviewer for low-confidence cases. No code.`
**P4** 🟢 `Here are 3 designs: [paste]. Which breaks which rule in problem_statement.md? Don't edit any files.`
**P5** 🟣
```text
I choose B, because the ordering and policy rules are exact, and the LLM is needed only
where the input is unstructured (PDFs, screenshots, free-text intent). Step 1 only:
evaluate.py with status accuracy, step precision/recall, field accuracy and sequence
accuracy. I'm holding out case_03, 07, 12, 13, 16, 18, 21, 22, 24, 27 and 30 until the end.
```

**Phase 3: Build (19:45–01:00)**

**P6** 🔵 `Add identity.py: from the request email, find the user_id and every historical identifier via user_audit_log, using only changes at or before audit_at. Print it for 3 working samples.`
**P7** 🟣 `Add evidence.py: parse JSON, SQL and log files with code; send the PDFs and PNGs to claude-sonnet-5-5 and return JSON {system_id, resource_id, identifiers_present[], captured_at}. Cache by file_id. Show me the 11 PNG results so I can check them.`
**P8** 🟣 `Add state.py and policy.py: the latest state per record at audit_at; apply deletion_rules; detect active sync, import and restore flows from system_activity. Then steps.py with the exact sort rule. Score on the working samples.`
💬 *"status 20/21, step F1 0.91, sequence 18/21…"* (illustrative)
**P9** 🟣 `Show me the status miss and the 3 sequence misses. Which rule did we break?`
**P10** 🟣 `You said 4 steps are impossible to verify. Show me the exact rows that prove it.` ✅ *The best moment of my real October transcript; keep doing this.*
**P11** 🧑→🟣 `Teach-back: "a case is COMPLETE only if every copy got its treatment, no active flow can recreate it, kept records hold only permitted identifiers, and required records still exist." Correct me.`
**P12** 🔵 `Add intent.py: claude-haiku-5-5 classifies request_text as deletion / not deletion / unclear, with a quote. Unclear goes to a rule fallback.`

**Phase 4: Review (~23:00)**: ❌ *I asked for the chat to be made to "look professional" instead.*

**P13** 🟢
```text
Audit output.csv: 518 rows; order equals deletion_requests.csv; steps_json parses; step_no
1..n; phase and operation order; allowed operation/state pairs; COMPLETE has only
VERIFICATION steps with evidence; INCOMPLETE fixes and checks have empty evidence;
NOT_APPLICABLE is []. Row IDs. Don't edit files.
```
**P14** 🟣 `Codex found 3 issues: [paste]. I accept 1 and 2. I reject 3 (JSON key order differs from the example), because the statement says the grader ignores key order and whitespace. Fix 1 and 2 only, then re-run the scorer and the validator.`

**Sleep 01:00–07:00.** ❌ *I submitted at 02:40 with 16 hours unused, and did the interview at 3 AM.*

**Phase 5: Deliver (07:00–14:00)**

**P15** 🟣 `3 own cases: an email changed before the request; a re-sync after deletion; a request saying "please don't delete, just update my phone". Add them to evaluation/ and show the results.`
**P16** 🟣 `Now score the held-out samples for the first time. Report honestly.`
**P17** 🔵 `Write evaluation_report.md (status, step, field and sequence accuracy; own cases; failures + fixes from iterations.md) and usage_report.md from the real run counts.`
**P18** 🟣 `Pre-submit: compare the first 5 IDs of output.csv with deletion_requests.csv; 518 rows; unzip code.zip into a temp folder and run it from the README.`

---

## 6. Grade yourself like a judge

**Where my 55.6 came from, and where 85 comes from:**

| Part | Me, Oct | #1, Oct | Top-10 target | What closes the gap |
|---|---|---|---|---|
| Output /30 | 28.5 | 28.8 | 28 | Already there: keep the input order |
| Code /30 | 14.7 | 25.2 | 24 | Clear modules; LLM in the right places; no dataset tricks; tests |
| Interview /30 | 8.7 | 25.8 | 24 | Rested; structured answers with numbers; 2 mocks |
| Transcript /10 | 3.7 | 8.8 | 9 | My decisions, my checks, Codex accepted **and** rejected |

| Part | Top-10 looks like here | How to check |
|---|---|---|
| **Output** (30) | 518 rows, input order; held-out status 10/11, sequence 9/11; evidence ≤ `audit_at` | The scorer; compare the first 5 IDs by eye |
| **Code** (30) | One module per stage; prompts in files; every rule general (no "seconds fingerprint" tricks); validator; caches | Unzip into a temp folder; follow only the README |
| **Interview** (30) | A 60-second pitch with a number; case_09 walked through; "we prompted, we didn't train" | Record 2 mocks; replay them |
| **Transcript** (10) | Summary with 3 traced cases; "I choose B because…"; "show me the rows"; Codex findings judged | Read `log.txt` like a judge |

*October's code scored 14.7/30. My guess at why: AI only at the edges, and dataset-specific tricks such as a timestamp "seconds fingerprint". Keep every rule general and explainable.*

---

## 7. The interview
*October: Q1 6/10 (no structure, no number); Q2 4/10 (I said "we have to train the LLMs", which is wrong).*

1. **"Explain your solution in a minute."** → "Deletion dashboards say 'complete' when data still exists. My agent finds every identity the user ever had, reads the evidence as of the audit time, applies the 15 policy rules, and writes ordered findings, fixes and checks. On the held-out samples: status X of 11, step F1 Y."
2. **"How is AI used?"** → "Where interpretation is needed: deciding whether the free-text request is really a deletion request, and reading PDFs and screenshots into structured facts. Where proof is needed (policy, ordering, dates) it's Python. **We prompted models with structured outputs; we didn't train anything.**"
3. **"Why trust evidence over `reported_status`?"** → "The statement calls reported results claims. A sync job can recreate data after a 'successful' delete; only the evidence at audit time shows the real state."
4. **"Walk through case_09."** → "The account is already gone, but a backup still has an active restore path, so it's INCOMPLETE. Finding: restore risk on backup_4978, citing evidence_93. Fix: block the restore. Checks: the account is absent, the security audit record is still **present** because policy says retain it, and the restore is blocked."
5. **"Limitations?"** → "Reading screenshots can misread an ID, so I cached and spot-checked all 11 PNGs. Unclear requests fall back to rules, which may be cautious."

---

## 8. Practise it (mock drill)
1. Clone `github.com/interviewstreet/hackerrank-orchestrate-october26` into a practice folder **outside** `learning-log`, and open a fresh session there.
2. **3-hour mini mock:** Solo Hour (60 min) → design (20 min) → scorer + identity + steps for case_01, 05 and 09 (100 min).
3. **Full 8-hour redo:** everything above + evidence + policy + held-out score + both reports + one spoken interview mock. Then compare the new transcript with my real October log, decision by decision.
4. Grade yourself with §6 and the Master Guide's rubric; note the scores in `progress.md`.
