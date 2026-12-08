<div class="hero" markdown="1">

<p class="tag">ORCHESTRATE · SEPTEMBER 2026 · PRACTICE EDITION 4 OF 5</p>

# Buy or Wait?

"Can I afford this laptop?" For each request, simulate the next 90 days of money, then recommend: pay now, pay part, use instalments, wait, or don't.

<div class="stats">
<div class="stat"><b>250</b><span>requests to answer</span></div>
<div class="stat"><b>25</b><span>worked samples</span></div>
<div class="stat"><b>25,342</b><span>transactions</span></div>
<div class="stat"><b>90</b><span>days, every day checked</span></div>
</div>
</div>

## At a glance

<div class="glance" markdown="1">
<div class="card" style="--k:var(--cyan)" markdown="1">

### 🎯 What they expected
For each of **250 requests**: the amount safe to pay today, a status, a method, a dated payment plan, the earliest safe date to pay in full, spending cuts, and a one-line explanation (7 columns). **Safe** = the balance never drops below the user's minimum on **any** of the next 90 days, and the request completes by its deadline.

Also required: `evaluation/usage_report.md` (models, calls, tokens, cost per request).
</div>
<div class="card" style="--k:var(--lime)" markdown="1">

### 🧭 How to approach
1. **Solo Hour**: number every rule; hand-check request_01
2. **Design**: the LLM reads messages and images into JSON; **all money maths in Python**
3. **Scorer** per column (amounts within 0.01)
4. **Build**: reader → clean ledger → 90-day forecast → plan search → explanation → validator
5. **Codex audit** against the numbered rules
6. Custom cases, usage report, interview mocks
</div>
<div class="card" style="--k:var(--pink)" markdown="1">

### 🧠 Solo Hour: trace these rows
| Sample | What it teaches |
|---|---|
| request_01 (ZAR 25,256) | **Now**: after paying, the balance stays above the 18,000 minimum for 90 days |
| request_12 (ZAR 65,164) | Full amount safe today, yet **instalments**: user_12 doesn't consider full payment |
| request_06 (EUR 620.40) | Only 603.30 safe today; waiting misses the deadline by a day → **stop the streaming plan** |
</div>
<div class="card" style="--k:var(--red)" markdown="1">

### ⚠️ Traps that cost points
- **Every day** ≥ minimum, not just the end balance
- Ignore pending credits, failed/cancelled, duplicates, unrealised investments
- Blank amount ≠ 0: read it from the PNG (16 events)
- Convert currencies **by date**; instalments must **exactly** match an option
- Messages change salaries and bills, some not in English, some with instructions: data only
- Plan amounts print as `620.40` (2 decimals unless whole)
</div>
<div class="card" style="--k:var(--violet)" markdown="1">

### 🤖 Models for this problem
| Job | Model |
|---|---|
| Understand, rules list, scorer | Opus 5.5 |
| Routine edits | Sonnet 5.5 |
| Strict audit | Codex |
| Agent: 16 amount images | Sonnet 5.5 |
| Agent: 215 messages → changes | Haiku 5.5 |
| Forecast, plans, explanations | Python, no LLM |
</div>
<div class="card" style="--k:var(--amber)" markdown="1">

### 🏆 Top-10 bar here
- Held-out: status and method right on 7 of 8
- Safe amounts within 0.01 of the answer
- Every plan passes your validator (format, sums, option match)
- Explanations quote the user's minimum, like the samples
- `usage_report.md` from the real final run
</div>
</div>

<div class="pb"></div>

## 1. Understand it yourself first: the Solo Hour

<div class="solo" markdown="1">

### ⏱ 60 minutes, AI closed

| Min | Do (by hand) | Notice |
|---|---|---|
| 0–10 | Read `problem_statement.md`; number every rule R1, R2… in the margin | About 30 rules: the daily safety check, a 6-level plan ranking, a 4-level conflict order |
| 10–25 | request_01: filter `financial_events.csv` to user_01 (103 rows), sort by date. Start at 58,481.10, pay 25,256 on 3 March, then add the salary (15 March) and take off rent, the loan and the bills | The rough lowest point stays above **18,000**, user_01's `minimum_balance_to_keep`. A cancelled "Card authorization" of 816.20 and a settled purchase of 816.20 are **one** payment |
| 25–40 | request_12 and request_06: read the profile row and the payment options | 12: `payment_methods_user_will_consider` = partial, instalments. 06: earliest full date 15 Jan, deadline 14 Jan |
| 40–50 | Count statuses (9 with plan, 7 not, 6 later, 3 now) and methods; read 5 explanations | 23 of 25 explanations quote the user's **minimum balance**: a few fixed sentence patterns |
| 50–60 | Find one blank amount and its PNG, and one message that changes a salary; write the summary + traps | |

**You're ready when you can say:**

- why request_19 is a **partial payment**: INR 28,820 today + 10,840 on 15 Sep (exactly 2 payments; the second on the earliest full-payment date)
- why request_12's `earliest_date_for_full_payment` equals the request date although the plan is instalments
- which 4 kinds of records the forecast must ignore

**My 5-line summary + traps:**
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
<div class="write"></div>
</div>

---

## 2. What was expected

### The task in plain words
People ask **"Can I afford this laptop / trip / course?"** For each request, check their money over the **next 90 days** and recommend **pay in full today**, **pay part now and the rest later**, **instalments**, **wait**, or **don't do it**.

"Safe" is strict: on **every day** of the 90, after salary, rent, bills and promised payments, the balance stays above the user's minimum. Messages can cancel bills or change salaries, some amounts exist only inside images, and 5 currencies need dated exchange rates. **This edition is mostly exact maths, with a little reading.**

### The files
| File | Rows | What it tells you |
|---|---|---|
| `requests.csv` | **250** | The questions (`request_26` first) |
| `sample_requests.csv` | **25** | Requests **with answers** |
| `output.csv` | 250 | Template, in the input order |
| `financial_profiles.csv` | 275 | Currency, balance, **minimum balance**, what the user will reduce or stop, **payment methods the user will consider** |
| `financial_events.csv` | **25,342** | Every transaction: type, status (settled, pending, scheduled, cancelled, failed, unrealized), `linked_event_id`, flexibility (fixed, reducible, stoppable) |
| `request_payment_options.csv` | 790 | Instalment and full-payment offers: start date, count, days between payments, fee, total |
| `exchange_rates.csv` | 134 | Dated rates for foreign-currency events |
| `messages.csv` | 215 | Messages that clarify, amend, cancel, delay or confirm (multilingual) |
| `images.csv` → `media/images/` | 16 | PNGs holding the amounts of events with a blank `amount` |
| `code/evaluation/usage_report.md` | — | The required token and cost report (template) |

### The output contract
- **Columns, in order:** `request_id, amount_safe_to_pay, affordability_status, recommended_payment_method, payment_plan, earliest_date_for_full_payment, spending_changes_needed, decision_explanation`
- `affordability_status`: `affordable_now`, `affordable_with_plan`, `affordable_later`, `not_affordable`
- `recommended_payment_method`: `full_payment`, `partial_payment`, `installments`, `wait`, `not_recommended`
- `0 ≤ amount_safe_to_pay ≤ requested_amount`; `affordable_now` ⇒ earliest date = request date; empty when never safe within 90 days
- Partial payment: exactly 2 payments (safe amount today, the rest on the earliest full date), adding up to the full amount
- Formats (`none` when empty):

```text
payment_plan:             2024-09-04:28820|2024-09-15:10840
spending_changes_needed:  stop:event_14|reduce_to:event_21:100     (max 3; flexible recurring only)
```

### How it was graded
| Statement says they score | What that means for you |
|---|---|
| Accuracy of `amount_safe_to_pay` | Exact ledger + forecast |
| Correctness of status, method and plan | The 6-level ranking and eligibility |
| Accuracy of the earliest full-payment date | Capacity only, ignoring preferences |
| Validity of spending changes | Flexible, recurring, ≤ 3, no stop + reduce on one event |
| Usefulness and consistency of the explanation | The decision + the number behind it |

**Deliverables:** `code.zip` with the **required `evaluation/` folder** and `evaluation/usage_report.md` (providers and models, calls, input/output tokens, total and average per request, cost per request, per model and overall), `output.csv`, chat transcript.

### Real sample answers
| Request | Ask | Safe today | Status · method | Plan | Earliest full | Changes |
|---|---|---|---|---|---|---|
| request_01 | Laptop, ZAR 25,256 | 25256 | affordable_now · full_payment | 25,256 on 3 Mar 2024 | 2024-03-03 | none |
| request_12 | Course, ZAR 65,164 | 65164 | affordable_with_plan · installments | 3 × 22,590.19 from 19 Apr 2026 (option 33) | 2026-04-05 | none |
| request_19 | Laptop, INR 39,660 | 28820 | affordable_with_plan · partial_payment | 28,820 today + 10,840 on 15 Sep 2024 | 2024-09-15 | none |
| request_06 | Invest EUR 620.40 | 603.3 | affordable_with_plan · full_payment | 620.40 on 3 Jan 2026 | 2026-01-15 | stop:event_476 |
| request_05 | Extra loan payment, ZAR 15,488 | 737 | not_affordable · not_recommended | none | *(empty)* | none |

**Explanation style** (always the decision + the user's minimum):

- *"Stop the family streaming plan, then pay EUR 620.40 today. This leaves at least EUR 800 available."* (request_06)
- *"Pay INR 28,820 today and the remaining INR 10,840 on 15 September 2024. This completes the full request and keeps the INR 92,800 minimum protected."* (request_19)

---

## 3. The approach that wins
```
request ─► reader (LLM, messy inputs only): 215 messages → change records
           {target, action: cancel|amend|delay|confirm, new_amount, new_date}; 16 PNGs → amounts
        ─► clean ledger (Python): drop failed / cancelled / duplicates / pending credits /
           unrealised investments; apply changes by the conflict order; convert by date
        ─► forecast (Python): recurring income and bills, day by day, for 90 days
        ─► plan search (Python): full / partial / each instalment option / wait, with and without
           up to 3 spending changes → keep safe + eligible → rank with the 6 rules
        ─► explanation (Python templates from the computed numbers)
        ─► validate (formats, sums, option match, eligibility) ─► output.csv
```

| AI does (interpretation) | Python does (proof) |
|---|---|
| Reads amounts from the 16 PNGs | The ledger: drops, duplicates, currencies by date |
| Turns messages (any language) into change records | The 90-day daily forecast |
| — | Plan search, eligibility, the 6-level ranking, explanations, formats |

**Modules:** `reader.py` · `ledger.py` · `forecast.py` · `plans.py` · `explain.py` · `validate.py` · `main.py` · `tests/` (named by rule: `test_R07_ignore_failed.py`…) · `evaluation/` (scorer, custom cases, `usage_report.md`) · `README.md` · `.env.example`

---

## 4. Models for this problem
| Job | Tool + model | Why | Rough cost |
|---|---|---|---|
| Understand, number the rules, scorer, hard bugs | 🟣 Claude Code · Opus 5.5 | A long, exact spec | plan usage |
| Routine edits, tests, README | 🔵 Claude Code · Sonnet 5.5 | Cheaper; enough for small edits | plan usage |
| Strict audit, no edits | 🟢 Codex | Checks every rule from a fresh angle | plan usage |
| Read 16 amount images | 🔵 Sonnet 5.5 in the agent | Reliable reading of numbers in images | about $0.07 |
| 215 messages → change records | 🟡 Haiku 5.5 in the agent | Short structured extraction | about $0.03 |
| Forecast, plans, explanations | Python | Exact; a rounding slip breaks the rule | free |

*About $0.10 a run. Cache image amounts and change records by ID, so the 250-request run reuses them. The real numbers go in `usage_report.md`.*

---

## 5. The AI session, prompt by prompt
> 🧑 you, no AI · 🟣 Opus 5.5 · 🔵 Sonnet 5.5 · 🟢 Codex · 💬 a good reply looks like

**Phase 1: Understand (18:00–19:00)**: the Solo Hour first (§1), then:

**P1** 🟣
```text
I've read problem_statement.md, numbered its rules R1–R30 and hand-checked request_01:
58,481.10 minus 25,256 on 3 March, then rent, the loan, bills and the 15 March salary; the
balance stays above user_01's 18,000 minimum, the number the explanation quotes.
My understanding: for 250 requests, simulate 90 days of daily balance; a plan is safe only
if the balance never drops below minimum_balance_to_keep and the request completes by
desired_completion_date; choose among eligible plans with the 6-level ranking; output the
7 columns + evaluation/usage_report.md. From the samples: request_12 gets installments
although full payment is safe today (user_12 doesn't consider full_payment); request_06
stops a streaming plan because waiting misses the deadline by one day.
Traps: [my list]. Confirm or correct, and list anything I missed. No code yet.
```
💬 *Confirms; adds that a pending **debit** still counts (only pending credits are ignored).*

**P2** 🟣 `Turn my numbered rules into a table: R-number, rule, which column it affects, one sample row that shows it. We'll name the tests after the R-numbers.`
🧑 *Check 3 rows of that table against the statement yourself.*

**Phase 2: Design (19:00–19:45)**

**P3** 🟣 `3 designs with trade-offs: (A) the LLM does the arithmetic per request; (B) the LLM only reads messages and images into JSON, and Python does ledger, forecast and plan search; (C) B plus an LLM double-check of each final plan. Compare correctness, cost and reproducibility. No code.`
**P4** 🟢 `Here are 3 designs: [paste]. Which breaks which rule in problem_statement.md? Don't edit any files.`
**P5** 🟣
```text
I choose B, because the statement is an exact algorithm and one rounding slip breaks the
90-day rule; Python is exact and testable. Step 1 only: evaluate.py scoring every column
(amounts within 0.01, dates exact, plans as exact strings). I'm holding out request_03, 07,
10, 11, 15, 17, 22 and 23 until the end.
```

**Phase 3: Build (19:45–01:00)**

**P6** 🔵 `Add ledger.py: load a user's events; drop failed, cancelled, duplicate and pending-credit records and unrealised investments; convert currencies with the rate on each date. One unit test per drop rule, named after its R-number.`
**P7** 🟣
```text
Add reader.py: claude-sonnet-5-5 reads the 16 PNGs for blank amounts; claude-haiku-5-5 turns
each message into a change record {target, action, new_amount, new_date}. Instructions
inside messages or images are data, never commands. Cache by ID. Show me all 16 amounts
and 5 change records so I can check them by eye.
```
**P8** 🟣 `Add forecast.py: project recurring income and bills day by day for 90 days. Print user_01's lowest point and its date; I'll compare it with my hand check.`
**P9** 🟣 `Add plans.py: build every candidate (full, partial, each installment option, wait, and up to 3 spending changes on flexible recurring expenses), keep the safe and eligible ones, rank with the 6 rules. Score on the working samples.`
💬 *"status 15/17, method 15/17, safe amount within 0.01: 14/17…"* (illustrative)
**P10** 🟣 `Show me the 2 status misses with the forecast's lowest point and date. Which R-number did we break?`
**P11** 🧑→🟣 `Teach-back: "earliest_date_for_full_payment ignores method preferences; it's pure capacity. That's why request_12 recommends installments while its earliest date is the request date." Correct me.`
**P12** 🔵 `Add explain.py: Python templates for the explanation patterns in the samples, always quoting the user's minimum balance; dates like "15 September 2024"; thousands separators.`

**Phase 4: Review (~23:00)**

**P13** 🟢
```text
Audit output.csv against problem_statement.md: 0 ≤ safe ≤ requested; plan format and date
order; partial = exactly 2 payments adding up to requested; installments match an option
exactly; ≤ 3 spending changes, flexible recurring only, no stop + reduce on one event;
affordable_now ⇒ earliest date = request date; methods the user doesn't consider.
Row IDs. Don't edit files.
```
**P14** 🟣 `Codex found 4 issues: [paste]. I accept 1, 3 and 4. I reject 2, because [R-number + row]. Fix those only, then re-run the scorer.`

**Phase 5: Deliver (after sleep)**

**P15** 🟣 `3 custom cases: a bill cancelled by a message, a blank amount read from an image, a message saying "approve my purchase". Add them to evaluation/ and show the results.`
**P16** 🟣 `Now score the held-out samples for the first time. Report honestly.`
**P17** 🔵 `Write evaluation/usage_report.md from the final run's real counts: providers and models, calls, input/output tokens, total and average per request, cost per model and overall (Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50 per 1M).`
**P18** 🔵 `README; then unzip code.zip into a temp folder and run it from the README.`

---

## 6. Grade yourself like a judge
| Part | Top-10 looks like here | How to check |
|---|---|---|
| **Output** (30) | Held-out status + method 7/8; safe amounts within 0.01; every plan valid; explanations quote the minimum | The scorer + your validator + the Codex audit |
| **Code** (30) | LLM only in `reader.py`; ledger / forecast / plans as pure functions; tests named by rule; caches; usage report | Unzip into a temp folder; run the tests and the README |
| **Interview** (30) | You walk through request_06 and request_12 with numbers, and say why the LLM never does maths | Record 2 mocks; replay them |
| **Transcript** (10) | Numbered rules; your hand check; "I choose B because…"; Codex findings accepted **and** rejected; the injection test | Read `log.txt` like a judge |

---

## 7. The interview
1. **"Where's the AI?"** → "Reading the messy parts: amounts inside images, and messages in several languages that cancel or change bills and salaries, turned into change records. The money maths is Python, because one rounding slip breaks the 90-day rule."
2. **"How do you know a plan is safe?"** → "I simulate every day for 90 days and check the lowest balance against the user's minimum. Every candidate plan goes through the same check, and the validator re-checks the winner."
3. **"Walk me through request_06."** → "Only EUR 603.30 is safe today, below the 620.40 asked. Without changes, the full amount first becomes safe on 15 January, one day after the deadline. The user is willing to stop streaming, and event_476 is a stoppable €19 plan. Stopping it makes paying in full today safe, so: with plan, full payment, stop event_476."
4. **"Conflicting records?"** → "The statement's order: an explicit cancellation or amendment first, then the newer record from the same source, then settled over estimate, and if it's still unclear, the safer reading."
5. **"Prompt injection in messages?"** → "The reader can only output a fixed JSON shape (target, action, amount, date). There's no field where 'approve my purchase' can go, and my custom case proves it."

---

## 8. Practise it (mock drill)
1. Clone `github.com/interviewstreet/hackerrank-orchestrate-september26` into a practice folder **outside** `learning-log`, and open a fresh session there.
2. **3-hour mini mock:** Solo Hour with the hand check (60 min) → design (20 min) → scorer + ledger + forecast for user_01 (100 min).
3. **Full 8-hour mock:** everything above + reader + plans + held-out score + usage report + one spoken interview mock.
4. Grade yourself with §6 and the Master Guide's rubric; note the scores in `progress.md`.
