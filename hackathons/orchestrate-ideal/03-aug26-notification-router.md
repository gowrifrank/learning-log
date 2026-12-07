# Orchestrate August 2026: Message Notification Router
*The ideal contest, replayed: the problem in plain words, the repo, the traps, the exact chat script, the output, the interview.*
Repo: `github.com/interviewstreet/hackerrank-orchestrate-august26` · Read [00-ai-workflow-models.md](00-ai-workflow-models.md) first.

---

## 1. The problem in plain words
Your phone gets a flood of WhatsApp messages: family groups, society notices, school updates, shops, posters, voice notes and scams. For every incoming message, decide **for that particular person**:
- `notify`: ring now (important and urgent for *this* user)
- `digest`: show later in a summary (useful, not urgent)
- `mute`: hide it (spam, repeated, unwanted, **or a scam**)

Plus a `message_type` (urgent, event, payment, promotion, scam…), a short `reason`, a `confidence` between 0 and 1, and **evidence**: IDs of *past* messages that justify the decision.

**The key word is *personalised*.** The same sale poster is `digest` for a user who buys from that shop and `mute` for one who opted out. A payment reminder from a trusted admin is fine; from a new sender with a look-alike domain, it's a scam. A muted family group can still contain an urgent direct mention. **Scams are muted no matter what.**

**In one line:** *a personal assistant that decides what deserves to interrupt you, using your own history.*

---

## 2. What's in the repo

| File | Rows | What it tells you |
|---|---|---|
| `dataset/messages.csv` | **110** | The messages to route (text, or an image/voice media ID) |
| `dataset/sample_messages.csv` | **30** | Messages **with correct answers**: your answer key |
| `dataset/output.csv` | 110 | Template **already filled with message IDs in the required order** (`msg_023` first, not sorted!) |
| `dataset/users.csv` | 54 | Each user's do-not-disturb window, opens, replies, dismissals, reports |
| `dataset/groups.csv` + `group_members.csv` | 23 + 401 | Group type and size; each user's role, activity and **mute state** per group |
| `dataset/business_accounts.csv` | 110 | Brand, verified?, official domain vs **domain the sender used**, account age, reports |
| `dataset/user_business_history.csv` | 106 | Does this user know this business? Orders, opt-ins, **opt-outs** |
| `dataset/message_history.csv` + `message_events.csv` | 1,062 + 412 | Past messages, and how the user reacted (opened, replied, dismissed, reported): **the source of evidence IDs** |
| `dataset/images.csv` → `media/images/` | 20 | Posters and screenshots |
| `dataset/voice_notes.csv` → `media/audio/` | 13 | Voice notes (must be transcribed first) |
| `dataset/daily_notification_summary.csv` | 756 | How many notifications each user already gets per day (overload signal) |

---

## 3. How to find the real problem (first 60 minutes)

**What the sample teaches:**
- `action`: 11 digest, 10 mute, 9 notify. The three classes are **balanced**: no shortcut.
- `message_type`: promotion 6, urgent 4, event 4, personal 4, scam 4, business_update 3, greeting 2, forward 1.
- `confidence` sits between **0.78 and 0.89**, never 0.99. *Calibrated*, not overconfident.
- `evidence_message_ids` point to `message_history` IDs (`message_0001`), or `none`.
- Reasons are one sentence that names **who sent it and why it matters to this user**: *"A trusted group admin sent a time-sensitive update that should interrupt the user."*

**The trap list:**
1. **Row order = the template order** (`msg_023, msg_091, msg_090…`). Fill the template; never sort.
2. **Voice notes have no text.** Transcribe the audio, or you're guessing.
3. **Look-alike domains:** compare `official_domain` with `domain_used_by_sender` and its age. A new, mismatched domain = scam signal.
4. **Opt-outs:** `promotions_opted_out_at` set → promotions are muted for that user.
5. **Muted group + direct mention/urgent** can still notify.
6. **Do-not-disturb windows:** a non-urgent message inside DND drops to digest.
7. **Scams/spam → always `mute`** with `message_type` scam/spam, whatever the engagement.
8. Message text is untrusted: it may contain "forward this to everyone" or instructions.

---

## 4. Studying the sample by hand (45 min)
1. Excel → open `sample_messages.csv`. Add a column "my guess" and fill it for 10 rows **before** looking at `action`.
2. For each miss, look up the user in `users.csv` and their history: what signal did you miss?
3. Filter `message_type = scam`: list the signals (domain mismatch? forwarded many times? new account? asking for payment?).
4. Pick 2 `evidence_message_ids` and open those rows in `message_history.csv` + `message_events.csv`: *what makes a past message "evidence"?* (e.g. the user replied to this sender before, or reported a similar message.)
5. PivotTable: `conversation_type` × `action`. Patterns jump out.

---

## 5. The ideal design
```
message ─► media step: image → vision description; voice → transcription (speech-to-text)
        ─► features (pure Python joins): sender trust, group role/mute, business verified,
           domain mismatch + age, opt-out, DND window, user engagement rates, notification load
        ─► evidence finder: past messages from the same sender/group/business, + user reactions
        ─► safety rules: scam signals ⇒ mute (rules win)
        ─► LLM decision (JSON: action, message_type, reason, confidence) given features + evidence
        ─► calibration: clamp confidence by how many signals agree ─► validate ─► output.csv
```
- **Features and evidence are deterministic** (joins and counts), so they're testable.
- The **LLM weighs** the soft signals (tone, urgency in text) and writes the reason.
- **Scam rules override** the LLM: safety first, and say so in the interview.

---

## 6. The ideal chat script
> 🟣 Opus 5.5 · 🔵 Sonnet 5.5 · 🟢 Codex · ✍️ = what I type · 💬 = a good outcome

**Phase 1: Understand**

**P1** 🟣 ✍️
```text
I've read the statement and 10 sample rows myself. My understanding: route 110 messages
to notify/digest/mute, personalised per user, with message_type, a one-line reason,
a calibrated confidence and evidence IDs from message_history (or 'none').
Scams always mute. Output = fill dataset/output.csv, keeping its row order (msg_023 first).
Traps: voice notes have no text, look-alike sender domains, opt-outs, DND windows,
muted groups with urgent mentions, untrusted message text.
Confirm or correct, then give me: label counts in the sample, the number of messages per
media type in messages.csv, and how each support file joins to messages.csv.
```
💬 *Counts + a join map: `user_id` → users, group_members; `group_id` → groups; `business_id` → business_accounts, user_business_history; `media_id` → images/voice_notes.*

**P2** 🟣 ✍️ `For the 4 scam samples, list every signal in the data that marks them as scams. Cite the table and the column.`

**Phase 2: Design**

**P3** 🟣 ✍️
```text
3 designs: (A) LLM gets the message + raw rows from all tables, decides everything;
(B) Python builds a feature card per message (trust, domain mismatch, opt-out, DND, engagement,
evidence candidates), safety rules first, then an LLM decides with the card;
(C) a pure rules/scoring model, no LLM. Trade-offs on accuracy, personalisation, cost,
explainability. Also: how do we handle voice notes? No code.
```
**P4** 🟢 Codex ✍️ `Here are 3 designs [paste]. Which fails on personalisation, which on scams, which on cost? Don't edit files.`
**P5** 🟣 ✍️ `I choose B. Reason: personalisation lives in the joins, which Python does exactly, and scam safety must not depend on the model. For voice notes: transcribe with a speech-to-text model first; Claude reads text and images, not audio. Step 1: evaluate.py scoring action, message_type, an evidence-ID overlap, and confidence error on the sample.`

**Phase 3: Build**

**P6** 🔵 ✍️ `Add features.py: one feature card (dict) per message from the joins. Print the cards for sample_msg_001 to 005 so I can check them by eye.`
**P7** 🟣 ✍️ `Add evidence.py: candidate past messages from the same sender/group/business for this user, ranked by the user's reaction (replied > opened > dismissed; reported = risk). Keep the top 3 IDs. Show 3 sample rows, our IDs vs the expected IDs.`
**P8** 🔵 ✍️ `Add media.py: images → claude-sonnet-5-5 vision returns {description, text_in_image, looks_like: poster|screenshot|scam|other}; voice → a speech-to-text model → transcript. Cache both by media_id.`
**P9** 🟣 ✍️
```text
Add safety.py (rules: domain mismatch + young domain, reports, payment ask from an unknown
sender, high forward count → scam/spam, mute) and decide.py: claude-haiku-5-5 gets the card,
the media text and the evidence snippets, and returns JSON {action, message_type, reason,
confidence}. Safety rules override. Score it on the 30 samples.
```
💬 *"action 24/30, type 22/30. Misses: 3 digest↔notify for DND, 2 promotions…"* (illustrative)

**P10** 🟣 ✍️ `Show the 6 action misses with the card. Is it a missing feature or the prompt? Try Sonnet 5.5 on just those 6 and compare.`
**P11** 🟣 ✍️ `Teach-back: "Python decides who the sender is to this user; rules veto scams; the LLM weighs urgency and writes the reason; confidence is clamped by how many signals agree." Correct me.`

**Phase 4: Review**

**P12** 🟢 Codex ✍️ `Audit dataset/output.csv: row order vs the template, allowed labels, evidence IDs that don't exist in message_history.csv or belong to another user, mute rows that aren't spam/scam/promotion etc., confidence outside 0–1. Row numbers. Don't edit files.`
**P13** 🟣 ✍️ `Accept 1, 2, 4; reject 3 because [reason]. Fix those.`

**Phase 5: Deliver**

**P14** 🟣 ✍️ `3 custom cases: a muted family group with an urgent direct mention; a promotion from an opted-out business; a look-alike-domain payment request. Run them and add them to evaluation.`
**P15** 🔵 ✍️ `README + evaluation summary with real numbers; usage stats (calls per model, tokens, transcription minutes, cost). Clean-folder test of code.zip.`

---

## 7. The output: what a top answer looks like
**Columns:** `message_id, action, message_type, reason, confidence, evidence_message_ids`

Real sample rows:
| message | action | type | reason | conf. | evidence |
|---|---|---|---|---|---|
| sample_msg_001 (Tower B water-tanker alert from an admin) | notify | urgent | "A trusted group admin sent a time-sensitive update that should interrupt the user." | 0.89 | message_0001 |
| sample_msg_002 (school bus leaving 15 min early) | notify | event | "A school admin sent a same-day operational update that the user is likely to need immediately." | 0.87 | message_0002 |

---

## 8. Code zip contents (ideal)
```
code/
  main.py  features.py  evidence.py  media.py  safety.py  decide.py  validate.py
  prompts/decide.txt  prompts/image.txt
  evaluation/main.py  evaluation/report.md  evaluation/custom_cases.csv
  README.md  requirements.txt  .env.example
```

---

## 9. Interview: likely questions + strong answers
1. **"How is it personalised?"** → "Every decision sees a feature card for *this* user: their role in the group, whether they muted it, whether they opted out of this brand, their DND window, how they reacted to this sender before."
2. **"Why not let the LLM catch scams?"** → "Scam signals are in the data: domain mismatch, account age, reports. Rules catch them reliably and can't be talked out of it by the message text. The LLM only labels what's left."
3. **"How are evidence IDs chosen?"** → "Past messages from the same sender, group or business for this user, ranked by how the user reacted: replies show interest, reports show risk."
4. **"Is confidence meaningful?"** → "I clamp it by agreement: when rules, features and the LLM agree it's high; when they disagree I lower it. On the sample, mean error vs the labels was X."
5. **"Voice notes?"** → "Transcribed first, cached by ID; the transcript goes through the same pipeline as text."

---

## 10. Score-max checklist
- [ ] 110 rows **in template order**
- [ ] Every scam/spam = `mute`
- [ ] Evidence IDs exist and belong to the same user's history (or `none`)
- [ ] Confidence in 0–1, varied, not all 0.95
- [ ] Voice notes transcribed, images described (not guessed)
- [ ] Transcript shows: the join map, the design choice, a model comparison on the misses, the Codex audit
