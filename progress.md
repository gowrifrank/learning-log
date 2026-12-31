# 📅 Progress Tracker
> Where I am and what's waiting to be committed. Check **Pending commits** first every day.

## ⏳ Pending commits
| Commit on | What | Commit message |
|---|---|---|
| 27 Oct | ~~🟠 HackerRank The Minion Game~~ ✅ done 18 Nov · 🔁 retype LeetCode 42 from memory + dig into it (tonight or 28 Oct) | |
| next | 📆 **Revision #1 (Days 01–07 + all problems):** study [lessons/revision-1.md](lessons/revision-1.md), then a long quiz (10–15 questions per topic) logged in quiz-log.md. ✅ Topic 1 passed (retake 90%). ⏭ 29 Oct: 3 empty-case drills, then Topic 2 (conditions) | |
| after the revision quiz | **Day 08: sets & tuples** | `Day 08: ...` |
| 16 Dec | 🤖 **AI books v2**: `lessons/ai-from-scratch.md` (46 chapters) + `lessons/ai-mastery.md` (L0–L9 missions) rewritten around one made-up Little Factory, answered "Check yourself" boxes, all the new work terms; Tech Map `Cuopt` row fixed; all PDFs rebuilt (`study-pack/`, `cheatsheet/`, `build_study_pack.py`) | `AI books v2: one Little Factory example, answered checks, ~40 new terms` |

> 📈 **From 22 Oct:** weekdays = **LeetCode Medium + HackerRank Medium/Easy**. Easy problems on weekends, holidays and tough days.


> Once something is committed, move it to the **Lessons** table below.

## 🌧 Rainy-day bank
> **Max 1 LeetCode + 1 HackerRank commit per day** (from 26 Oct). Extra solutions wait here and get committed on a later day, e.g. a day with no problem solved. Docs and lessons can be committed any time.

| Solved on | Site | Problem | File |
|---|---|---|---|
| 2026-11-27 | LeetCode | 349 Intersection of Two Arrays (first try) | `leetcode/2026-11-27_0349_intersection_of_two_arrays.py` (on disk, not committed yet) |
| 2026-12-02 | LeetCode | 347 Top K Frequent Elements (Medium) | `leetcode/2026-12-02_0347_top_k_frequent_elements.py` (on disk, not committed yet) |
| 2026-12-16 | LeetCode | 238 Product of Array Except Self (Medium, Blind 75) | `leetcode/2026-12-16_0238_product_of_array_except_self.py` (on disk, not committed yet) |

## 📥 To upsolve (not committed — unsolved during contest)
> Attempted but not AC. Code + bug diagnosis live in [approaches.md](approaches.md); the file itself doesn't go on GitHub until it passes.

| Date | Site | Problem | Note |
|---|---|---|---|
| 2026-12-05 | LeetCode | 4132 Valid Prefix Sum Rearrangement (Biweekly 197 Q2) | Attempt used wrong checks (pair-sum loop instead of prefix-sum logic); key insight found: last prefix sum = total sum, so `sum(nums) == k` ⇒ impossible. Need full problem text (examples 2–3, constraints) to finish properly. |

## 📘 Lessons
| Day | Topic | Written | Committed |
|---|---|---|---|
| 01 | print, variables | 2026-10-12 | ✅ 2026-10-12 (fix on 10-13) |
| 02 | input, int, f-strings, if/else | 2026-10-13 | ✅ 2026-10-13 |
| 03 | loops: for, range, while | 2026-10-13 | ✅ 2026-10-14 |
| 04 | strings: index, slice, methods, compare | 2026-10-14 | ✅ Part 1 on 2026-10-14, rest + all docs on 2026-10-15 |
| 05 | lists, sort vs sorted, break | 2026-10-14 | ✅ 2026-10-16 (5 commits, one per part) |
| 06 | functions, return vs print, break vs return | 2026-10-15 | ✅ 2026-10-17 (6 commits, one per part) |
| 07 | dictionaries | 2026-10-17 (lesson), Parts 1–2 on 2026-10-18 | ✅ Parts 1–2 2026-10-18 · Parts 3–4 2026-10-21 · bonus Two Sum (own sorted-list algorithm) 2026-10-22 |
| 08 | sets & tuples (unpacking, swap, return two values, set maths, "seen before?") | 2026-11-17 | ✅ 2026-11-23 (Ex 1–6; bonus LeetCode 217 open) |
| 09 | files & JSON (open/with, w/a/r, text vs number, json.dump/load, word counts to JSON) | 2026-11-27 | ✅ 2026-12-09 (Ex 1–6 + set bonus; explain-back answered; HackerRank Intro to Sets bonus still open) |
| 10 | list comprehensions (filter, if/else, dict and set comprehensions) | 2026-12-09 | not started (lesson drafted) |

## 🤖 AI track: newbie → veteran (from 9 Dec 2026)
> Reference (v2, 16 Dec): [lessons/ai-from-scratch.md](lessons/ai-from-scratch.md) (the understanding: 46 chapters, one a day) + [lessons/ai-mastery.md](lessons/ai-mastery.md) (the skills: L0–L9, each with a Little Factory mission and a "Done when" list). Both use the same made-up Little Factory. The handbook's content now lives in AI From Scratch ch 10, 20, 41–44, 46 and the glossary. The capstone is a real work pipeline; its plan stays private (not in this repo).

| Date | What | Status |
|---|---|---|
| 2026-12-09 | Handbook written (Parts 1–8); AI Mastery linked to it | ✅ written · merged into AI From Scratch v2 on 16 Dec · `lessons/ai-handbook.md` (untracked) can go once I OK it |
| 2026-12-16 | AI From Scratch v2 + AI Mastery v2 rewritten (one continuous example, answered checks, all work terms) | ✅ written · PDFs rebuilt · ⏳ not committed |
| next | **AI From Scratch ch 1** (one chapter a day) + **AI Mastery L0 mission** (the two-minute talk) | ⏳ |
| next | AI Mastery L2 needs Ollama (home PC, or any machine): `ollama pull gemma4:e2b` | later |

## 📚 Big study books (living documents, [books/](books/README.md))
> A book that exists is not a chapter that is learned: a chapter counts when its quiz is answered without looking and its program was changed and run.

| Book | State | Chapters learned |
|---|---|---|
| Robots From Zero (robotics & physical AI) | ✅ first edition 2026-12-31: 78 chapters, A4 + phone PDF | 0 / 78 |
| Python From Zero (from "what is Python?" to high-level DSA) | ✅ first edition 2026-12-31: 77 chapters, A4 + phone PDF | 0 / 77 |

## ⏱ Weekly hours (target: 10–12 h on weekdays, weekends = bonus)
| Week | Dates | Weekday h | Weekend h (bonus) | Topics covered | Backlog |
|---|---|---|---|---|---|
| 1 | 12–18 Oct | — (not tracked) | — | Days 01–06, Day 07 parts 1–2, Sunday review | Day 07 parts 3–4 |
| 2 | 19–25 Oct | Mon ≈ 1.5 h · Tue ≈ 0.5 h · Wed ≈ 3 h · Thu ≈ 3 h · Fri ≈ 2.5 h | Sat ≈ 2 h · Sun ≈ 4.5 h (HackerRank Orchestrate hackathon overnight + Fizz Buzz) | Mon: 2027 roadmap, LeetCode 1480 · Tue: LeetCode 1108 · Wed: LeetCode 344, HackerRank Lists, cheat sheet, Day 07 parts 3–4 · Thu: Day 07 bonus Two Sum ✅, LeetCode 2149 + HackerRank Word Order (first Mediums) · Fri: LeetCode 2161, HackerRank Merge the Tools | Day 08 (no rush, variable pace) |
| 3 | 26 Oct–1 Nov | Mon ≈ 3 h · Tue ≈ 1 h · Wed ≈ 3.5 h · Thu ≈ 1 h · Fri ≈ 1 h | Sat ≈ 1 h · Sun ≈ 2 h (micro1 sample test, sync kit for two machines, Weekly Contest 526) | Mon: LeetCode 1689 (own greedy on paper → max digit), HackerRank Piling Up! (4th star), contest rules (LeetCode weekly/biweekly), new Add·Remove·Loop book, Revision #1 pack, Study Pack PDFs · Tue: LeetCode 42 (first Hard) · Wed: LeetCode 1920 (first try!), HackerRank Find a String, Python reference guide (types, ranges, built-ins) + Revision quiz 1 (Basics, Types, Built-ins, Operators) 8.5/15 → reference rewritten with ✅/❌ examples → retake 13.5/15 (90%) ✅ → variety quiz 8.4/10 (84%) ✅ · Thu: LeetCode 1281 (digits: own string loop + DIGIT PEEL alternative), `int()` text rule · Fri: LeetCode 1342 (guard clause for 0), Orchestrate 12 Dec confirmed, micro1 Eval Hackathon · Sat: LeetCode 9 (two versions, follow-up solved), micro1 eval topic chosen (CAD → USD + composition) · Sun: micro1 sample test (HackerRank slot), `claude-context` sync kit, **Weekly 526: Q1 solved solo** (4097) | Day 08 waits for Revision #1 + quiz |
| 4 | 2–8 Nov (vacation from 3 Nov) | Mon ≈ 0.5 h · Tue ≈ 0.1 h · Wed ≈ 0.1 h · Thu ≈ 0.5 h · Fri ≈ 0.1 h | Sat ≈ 0.3 h · Sun ≈ 0.3 h (Diwali) | Mon: LeetCode 58 (fixed `print` → `return`, `append` list-in-list) · Tue: train day, LeetCode 1920 committed from the bank · Wed: progress update · Thu: LeetCode 2011 (first try) + 1470 · Sat: LeetCode 1431 (first try), contest rules (no penalty for skipping) · Sun: LeetCode 1678 (`.replace()` refresher) | 1561 Coins (Medium) |
| 5 | 9–15 Nov (vacation until 15 Nov) | Mon ≈ 0.1 h · Tue ≈ 0.1 h · Wed ≈ 0.1 h · Thu ≈ 0.1 h · Fri ≈ 0.1 h | Sat ≈ 0.1 h · Sun ≈ 0.1 h | Mon: LeetCode 1832 committed from the bank · Tue: LeetCode 2114 (tired day, code given; redo solo) · Wed: LeetCode 1816 (busy day, code given; `join` introduced) · Thu: LeetCode 1365 (code given) · Fri: LeetCode 1528 (code given) · Sat: LeetCode 1295 (code given) · Sun: LeetCode 2160 (code given) | 1561 Coins (Medium) · Day 08 · **after 15 Nov: relearn + redo 2114, 1816, 1365, 1528, 1295, 2160 solo** |
| 6 | 16–22 Nov (back at the office) | Mon ≈ 0.5 h · Tue ≈ 0.7 h · Wed ≈ 1.5 h · Thu ≈ 1 h · Fri ≈ 0.1 h | Sat ≈ 2 h (Biweekly 196) · Sun ≈ 1.5 h (Weekly 529) | Mon: warm-up 1.5/4, LeetCode 2114 **solo redo** (spaces + 1), HackerRank String Split and Join (first try) · Tue: Day 08 lesson written, phone numbers scrubbed from git history, LeetCode 151 (**own Medium**), HackerRank Mutations · Wed: `self` explained, LeetCode 1561 (**own Medium**, GREEDY on paper; `sorted` vs `.sort()`), HackerRank The Minion Game (**own Medium**, COUNT EACH SPOT'S SHARE; the `or` trap) · Thu: `\|` PDF fix, Day 08 Ex 1 ✅ (tuples), LeetCode 128 (sets; start rule given on an off day), sets have no order · Fri: LeetCode 2785 given (not done) · Sat: contest rules (no help while live, rating if registered), 🏆 **Biweekly 196: Q1 solo** · Sun: 🏆 **Weekly 529: Q1 solo** | **Day 08 Ex 2–6** · LeetCode 2785 Sort Vowels · upsolve Q2 of both contests → re-teach Day 07 dictionaries (not clicking yet) · relearn 1365, 1528, 1295, 2160, **128** · Mutations slice challenge |
| 8 | 30 Nov–6 Dec | Mon ≈ 1.5 h · Tue ≈ 0.6 h · Wed ≈ 1.5 h · Thu ≈ 1 h | | Mon: LeetCode 49 (**own Medium**, dictionary of lists) · Wed: LeetCode 347 (Medium; dict has no `.sort()`, BEST SO FAR over a dict) · Thu: LeetCode 442 (**own Medium**, first try; time vs space), cheat sheet 8b tuples & sets | HackerRank Symmetric Difference (still open) · ~~HackerRank Sales by Match~~ ✅ · 1 Hard (**postponed, date open**; Wed 2 Dec = 1 LeetCode Medium + 1 HackerRank only) · Day 09 |
| 7 | 23–29 Nov | Mon ≈ 2.7 h · Tue ≈ 1 h · Wed ≈ 0.5 h · Fri ≈ 2.5 h · Sat ≈ 0.5 h · Sun ≈ 0.8 h | | Mon: warm-up (unanswered), LeetCode 2785 (**own Medium**; `or` trap 2nd time, `str()` vs `join`), HackerRank No Idea! (**own Medium**, sets; `else` vs `elif` for 3 cases), 🏁 **Day 08 complete** (Ex 2–6: swap, `min_max` + unpack, shadowing `min`, unique words, set maths, first repeat) · Tue: warm-up 2.75/3, Orchestrate post-mortem + Dec plan, LeetCode 217 (Day 08 bonus, both ways) | **Tue 24 Nov plan:** LeetCode Medium + HackerRank Medium + Day 08 bonus LeetCode 217 (→ bank) + Day 07 dictionaries re-teach · upsolve both contest Q2s · commit 4116 from the bank · re-teach Day 07 dictionaries |

> ⏱ **Hours are estimated automatically** by Claude from session activity (screenshot clocks, file edits, commit times), so I don't have to note them down. They're rough (±30 min).
> 🌿 **Variable pace (from 20 Oct):** family comes first. Streaks (LeetCode + GitHub) are the daily minimum; lessons move at whatever pace life allows.

## 🔥 HackerRank
| Date | Problem | Result |
|---|---|---|
| 2026-10-13 | Python If-Else | ✅ |
| 2026-10-13 | Arithmetic Operators | ✅ |
| 2026-10-13 | Python: Division | ✅ ⭐ 1st star |
| 2026-10-13 | Loops | ✅ (after an off-by-one fix) |
| 2026-10-14 | Print Function | ✅ ⭐⭐ 2nd star |
| 2026-10-15 | Find the Runner-Up Score! | ✅ (after fixing `map` → `list(map(...))` and adding `break`) |
| 2026-10-16 | Write a function (leap year) | ✅ solved on my phone 📱 (90/110 pts, 20 to ⭐⭐⭐) |
| 2026-10-17 | Finding the percentage | ✅ (after fixing a leftover loop variable: `name` → `query_name`) |
| 2026-10-18 | Nested Lists | ✅ using the STEP-comments method (steps 3–5 written myself) |
| 2026-10-21 | Lists | ✅ (function per command + if/elif dispatch; built-in .insert/.remove + int()) |
| 2026-10-22 | Word Order | ✅ **first Medium** (COUNTING pattern; fixed counting letters instead of words) |
| 2026-10-23 | Merge the Tools! | ✅ Medium (own window logic first; walkthrough for `ch not in result` + reset per piece) |
| 2026-10-26 | Piling Up! | ✅ Medium ⭐⭐⭐⭐ **4th star** (own pop-from-the-ends idea; fixed `pop(value)`, added top check + `ok` flag after a walkthrough) |
| 2026-10-28 | Find a String | ✅ Easy (**own sliding-window `find()` idea**; fixed `flag == "True"` → `pos != -1`) |
| 2026-11-16 | String Split and Join | ✅ Easy (**own code, first try**: `split` → `"-".join`; first HackerRank since 1 Nov) |
| 2026-11-17 | Mutations | ✅ Easy (list → change → `"".join`; learned **iterable / immutable**; fixed `list[...]` → own variable). Challenge: the slice version |
| 2026-11-18 | The Minion Game | ✅ 🔥 **Medium** (paper first: who = first letter, how much = letters left; own countdown `multiplier`; fixed `append` (whole word = 1 item), list `.lower()`, and the `or` trap → `not in "AEIOU"`). Pending since 27 Oct ✅ |
| 2026-11-23 | No Idea! | ✅ 🔥 **Medium** 50/50 (sets for fast `in`; own idea: keep everything as text, no `int()`; fixed `input` without `()`, and `else` → `elif value in B` for the "neither" case). 20 points from the Python gold badge |
| 2026-11-27 | The Captain's Room | ✅ Easy (**own dictionary COUNTING idea**, first dict by hand since Day 07; 390/400, 10 from Python gold) |
| 2026-12-01 | Sales by Match | ✅ Easy · Problem Solving badge 154/200 (dict counting right first time; fixed `/` → `//`, `print` → `return`) |
| 2026-11-27 | Check Strict Superset | ✅ Easy · 🏅 **PYTHON GOLD, 5 stars (max), 400 points** (`>` + all-must-pass flag). 🌧 In the bank |

## 🟠 LeetCode
| Date | Problem | Result |
|---|---|---|
| 2026-10-17 | 2235. Add Two Integers | ✅ Day 1 🔥 (profile: active days 1, max streak 1) |
| 2026-10-18 | 1929. Concatenation of Array | ✅ Day 2 🔥 (after fixing items vs positions + append) |
| 2026-10-19 | 1480. Running Sum of 1d Array | ✅ Day 3 🔥 (ACCUMULATOR; fixed `output[value - 1]`) |
| 2026-10-20 | 1108. Defanging an IP Address | ✅ Day 4 🔥 (own loop, first file in `leetcode/`) |
| 2026-10-21 | 344. Reverse String | ✅ Day 5 🔥 (two pointers; fixed an infinite loop + double reversal) |
| 2026-10-22 | 2149. Rearrange Array Elements by Sign | ✅ Day 6 🔥 **first Medium!** (two FILTER lists + take turns; fixed IndexError from mixing big/small list positions) |
| 2026-10-23 | 2161. Partition Array According to Given Pivot | ✅ Day 7 🔥 Medium (3 FILTER lists + `+`; fixed `pivot = []` overwriting the parameter and `nums` vs `nums[i]`) |
| 2026-10-24 | 1672. Richest Customer Wealth | ✅ Day 8 🔥 Easy (nested list + BEST SO FAR; fixed `range(list)` and a missing `:`; 0 ms) |
| 2026-10-25 | 412. Fizz Buzz | ✅ Day 9 🔥 Easy (exclusive conditions; fixed `range(1:n+1)`, `elif elif`, `str(i)`; 0 ms) |
| 2026-10-26 | 1689. Partitioning Into Minimum Number Of Deci-Binary Numbers | ✅ Day 10 🔥 Medium (own greedy on paper → max digit; BEST SO FAR; 0 ms) |
| 2026-10-27 | 42. Trapping Rain Water | ✅ Day 11 🔥 🔴 **first Hard!** (picture → fill-in-the-blank steps; left/right BEST SO FAR rows; assembled + pasted, retype later; 13 ms) |
| 2026-10-28 | 1920. Build Array from Permutation | ✅ Day 12 🔥 Easy (**first try, no hints**; `range(len(nums))` right first time; `nums[nums[i]]` inside-out) |
| 2026-10-29 | 1281. Subtract the Product and Sum of Digits of an Integer | ✅ Day 13 🔥 Easy (own string loop; fixed `list{n}` → `list("n")` → `str(n)` + `int(number)`; 0 ms) |
| 2026-10-30 | 1342. Number of Steps to Reduce a Number to Zero | ✅ Day 14 🔥 Easy (own `while num > 1` shortcut; fixed `num = 0` with a GUARD CLAUSE and `/` → `//`; 0 ms) |
| 2026-10-31 | 9. Palindrome Number | ✅ Day 15 🔥 Easy (string `[::-1]` after `reverse()` / `true` slips; **bonus no-string version first try**: DIGIT PEEL + `rev * 10 + digit`) |
| 2026-11-01 | 4097. Minimum Value of Merged Integers | ✅ Day 16 🔥 Easy · 🏆 **Weekly Contest 526 Q1, my first contest: solo, no AI, Accepted first try** (PAIRS step-2 loop + glue as text; 1 ms). Q2–Q4 parked for later |
| 2026-11-02 | 58. Length of Last Word | ✅ Day 17 🔥 Easy (own `split()` → `[-1]` → `len`; fixed `print` → `return` (null) and `append` list-in-list) |
| 2026-11-05 | 2011. Final Value of Variable After Performing Operations | ✅ 🔥 Easy (**own code, first try**; ACCUMULATOR with `+= 1` / `-= 1`; 0 ms) |
| 2026-11-05 | 1470. Shuffle the Array | ✅ Easy (own PAIRS loop; fixed `range(0, j * 2)` → IndexError → `range(n)`). Committed 6 Nov; **LeetCode Submit on 6 Nov after 05:30 IST** for that day's streak |
| 2026-11-07 | 1431. Kids With the Greatest Number of Candies | ✅ 🔥 Easy (**own code, first try**, 0 ms; next time: `max()` once before the loop) |
| 2026-11-08 | 1678. Goal Parser Interpretation | ✅ 🔥 Easy (Diwali 🪔; two `.replace()` swaps after a string-methods refresher) |
| 2026-11-08 | 1832. Check if the Sentence Is Pangram | ✅ Easy (own EARLY EXIT loop over the alphabet, `return True` after the loop). Banked on Diwali, committed 9 Nov; **LeetCode Submit on 9 Nov** for that day's streak |
| 2026-11-10 | 2114. Maximum Number of Words Found in Sentences | ✅ Easy (tired day: code given by Claude from the STEP skeleton, BEST SO FAR + `split()`). 🔁 **Redo solo later** |
| 2026-11-11 | 1816. Truncate Sentence | ✅ Easy (busy day: code given by Claude from the STEP skeleton, split → slice `[:k]` → `" ".join`). 🔁 **Redo solo later** |
| 2026-11-12 | 1365. How Many Numbers Are Smaller Than the Current Number | ✅ Easy (busy day: code given by Claude, loop in a loop + COUNTING). 🔁 **Redo solo after 15 Nov** |
| 2026-11-13 | 1528. Shuffle String | ✅ Easy (busy day: code given by Claude, pre-sized list + `"".join`). 🔁 **Redo solo after 15 Nov** |
| 2026-11-14 | 1295. Find Numbers with Even Number of Digits | ✅ Easy (vacation: code given by Claude, `len(str(num)) % 2` + COUNTING). 🔁 **Redo solo after 15 Nov** |
| 2026-11-15 | 2160. Minimum Sum of Four Digit Number After Splitting Digits | ✅ Easy (last vacation day: code given by Claude, sort the digits, smallest two in the tens places). 🔁 **Redo solo after 15 Nov** |
| 2026-11-16 | 2114. Maximum Number of Words Found in Sentences (**solo redo**) | ✅ 🔥 Easy (own idea: spaces + 1, with `+ 1` once on the return; fixed `range(len(...))` → loop over the list). Relearn list: 1 of 6 done |
| 2026-11-17 | 151. Reverse Words in a String | ✅ 🔥 **Medium** (own code: `split()` → `[::-1]` → `" ".join`; fixed slice `[len:-1]` → `[::-1]`). 1816 marked understood instead of redone |
| 2026-11-18 | 1561. Maximum Number of Coins You Can Get | ✅ 🔥 **Medium** (own code after finding the pattern on paper: GREEDY, sort → start at n → jump 2; fixed `sorted(piles)` thrown away → `piles.sort()`, and `+= 1` → `+= 2`; 74 ms) |
| 2026-11-19 | 128. Longest Consecutive Sequence | ✅ 🔥 Medium (off day: my set + counting walk, but only from `min`; final code given by Claude with the **start rule** `num - 1 not in set`). 🔁 **Redo solo** |
| 2026-11-21 | 4116. Assign Umbrella on Rainy Days | ✅ 🏆 **Biweekly Contest 196 Q1: solo, no AI** (True/False "needs" flags, safety check first in the `and`). 🌧 In the bank |
| 2026-11-22 | 4120. Count Dominant Elements | ✅ 🔥 🏆 **Weekly Contest 529 Q1: solo, no AI** (first / last / middle cases, `2 * x >= left + right`) |
| 2026-11-25 | 2215. Find the Difference of Two Arrays | ✅ Easy (own code; fixed `^` → `-` and doing the set maths twice) |
| 2026-12-01 | 387. First Unique Character in a String | ✅ Easy, **first try** (tight day; own manual position counter) |
| 2026-12-02 | 347. Top K Frequent Elements | ✅ **Medium, own code after hints** (dictionary COUNTING + BEST SO FAR ×k + `del` the winner; fixed `.sort()` on a dict, `<=` → `<`, `maxvalue` → `maxkey`). 🌧 In the bank |
| 2026-12-03 | 442. Find All Duplicates in an Array | ✅ 🔥 **Medium, own idea first try** ("seen exactly once" set toggle; O(n) time but not constant space; sign-flip idea noted for later) |
| 2026-11-30 | 49. Group Anagrams | ✅ **Medium, own code** (first DICTIONARY OF LISTS; fixed list-as-key, `dictionary = 1`, overwritten word, one shared list for all groups) |
| 2026-11-29 | 242. Valid Anagram | ✅ Easy (**own idea: two counting dicts + `==`**; fixed KeyError from position keys, int + str, wrong dict, last-letter compare) |
| 2026-11-28 | 383. Ransom Note | ✅ Easy (own dict COUNTING + use one up; fixed wrong loop string, leftover `letter`, missing count-0 check, `.value()` → `d[key]`) |
| 2026-11-27 | 2405. Optimal Partition of String | ✅ **Medium, own code** (GREEDY "boxes" + seen-set; fixed count start 1 and the lost repeat letter) |
| 2026-11-24 | 217. Contains Duplicate | ✅ Easy, Day 08 bonus (**own code, both ways**: `len` + `set` first, then the "seen before?" loop; cleaned out a stray `sort`, an always-True guard and `range(len)`; 0 ms) |
| 2026-11-23 | 2785. Sort Vowels in a String | ✅ 🔥 **Medium** (own code from the STEP skeleton; fixed `newstring = s` → `list(s)`, the `or` trap again → `in 'aeiouAEIOU'`, `str(list)` → `"".join`; 78 ms) |
| 2026-12-06 | 136. Single Number | ✅ Easy (own dict COUNTING; fixed `.values()` → `.items()` for the unpack; XOR CANCEL alternate noted for O(1) space) |
| 2026-12-07 | 238. Product of Array Except Self | ✅ **Medium, Blind 75** (first recursion attempt + nested-loop brute force tried, then taught prefix/suffix pass; shown full code after two tries per teaching rules). O(n) time, O(1) extra space (output array reused for both passes) |
| 2026-12-08 | 485. Max Consecutive Ones | ✅ Easy (own code, first try, 0 ms; ACCUMULATOR with a reset + BEST SO FAR). Tired day: swapped in after 724 was parked for tomorrow |
| 2026-12-09 | 1768. Merge Strings Alternately | ✅ Easy (own loop to the longer length; two fixes: leftover loop range, then `word1[i]` instead of the `[count:]` slice that started past the end). LOOP TO THE LONGER, GUARD EACH SIDE |
| 2026-12-10 | 1512. Number of Good Pairs | ✅ Easy (own nested loops + `and i < j`, first try, 0 ms). Easier problem chosen; 724 postponed again. ALL PAIRS (i < j) |
| 2026-12-11 | 1450. Number of Students Doing Homework at a Given Time | ✅ Easy (first try missed the start-time half of the rule and passed the Run by luck; fixed with `range(len(...))` and both checks joined by `and`). PARALLEL LISTS, SAME INDEX |
| 2026-12-12 | 1732. Find the Highest Altitude | ✅ Easy (own running total + BEST SO FAR starting at 0; Accepted 80/80, 0 ms). BEST SO FAR over a running total |
| 2026-12-13 | 2119. A Number After a Double Reversal | ✅ Easy (first try: `.reverse()` on a string, then leading zeros returned on the second reversal; fixed by converting to int between reversals; Accepted 129/129, 0 ms). No named pattern
| 2026-12-14 | 1550. Three Consecutive Odds | ✅ Easy (own index loop `range(len(arr) - 2)` with three odd checks joined by `and`; Accepted). FIXED-WIDTH WINDOW
| 2026-12-24 | 283. Move Zeroes | ✅ Easy (own append+remove, Accepted 75/75 but 716 ms / beats 6.41% — O(n²) because `.remove()` shifts; learned the O(n) **WRITE POINTER** version). WRITE POINTER
| 2026-12-27 | 🏆 Weekly 534 Q1. Maximum Reachable Level | ✅ Easy, 3 pt, **solved solo in the contest** (own simulation loop with a running `time` + `break` once the next level will not fit). Learned the O(1) **BUY IN BULK** version (`min(want, t // rate)` per price band) and binary search on the answer. BANDED COUNTING

**Queue:** see dated list in [schedule.md](schedule.md). Order: 1672 Richest Customer Wealth → 412 Fizz Buzz → 1342 Steps to Zero → 9 Palindrome Number → 58 Length of Last Word → 1512 Good Pairs → 1 Two Sum → 1920 Build Array from Permutation → 771 Jewels and Stones

## 🧰 "Use the input as storage" practice (once every 5 days, from 4 Dec)
> Pattern: **IN-PLACE MARKING** (sign flip, index as a hash). How to find it: see 442 in [approaches.md](approaches.md). One problem every 5 days, on any day it fits (12 Dec is the Orchestrate contest, so shift if needed).

| Target date | Problem | Level | Done |
|---|---|---|---|
| 9 Dec | 448. Find All Numbers Disappeared in an Array | Easy | |
| 14 Dec | 442 redo from scratch with the sign flip (explain `x - 1` and `abs`) | Medium | |
| 19 Dec | 645. Set Mismatch | Easy | |
| 24 Dec | 268. Missing Number | Easy | |
| 29 Dec | 287. Find the Duplicate Number | Medium | |
| 3 Jan | 41. First Missing Positive | Hard | |

## 📆 Sunday review (every week)
Go through everything from the week, about 30–45 min:
1. **quiz-log.md**: retry every ❌ question without looking
2. **mistakes-journal.md**: read Focus areas + this week's entries
3. **notes.md**: skim this week's sections and reword anything unclear
4. **approaches.md**: re-solve one problem a *different* way
5. **HackerRank**: re-solve one old problem from memory
6. Claude gives a **review quiz** (5–10 questions mixing the whole week)

| Week | Date | Done |
|---|---|---|
| 1 | 2026-10-18 | ✅ quiz 7/10 (weak: items vs positions, `.split()` output, `pass`/`continue`) |

## ⭐ Weak spot to focus on
**Navigating data: lists, dicts, parsing input.** Read [lessons/data-structures-guide.md](lessons/data-structures-guide.md) before each problem. Extra quiz questions on it in every Sunday review.

## 🏝 Vacation 3–15 Nov
Full plan: **[schedule.md](schedule.md)**: lessons Day 07–20 before 3 Nov, then a phone-only vacation pack (1 LeetCode + 1 HackerRank + 1 GitHub commit per day).

## 🎯 Long-term goals
- ⭐⭐⭐⭐ 4th HackerRank Python star ✅ (26 Oct, 260/400 points) → next: ⭐⭐⭐⭐⭐ gold at 400 points
- 🏆 LeetCode Biweekly 196 (Sat 21 Nov) + Weekly 529 (Sun 22 Nov): ✅ **Q1 solo in both** (4116, 4120). Next goal: **Q2 in a contest**
- 🏆 LeetCode Biweekly 198 (19 Dec) + Weekly 534 (Sun 27 Dec): ✅ **Q1 solo in both**. That is 4 contests in a row with Q1 — the standing goal is still **Q2 in a contest** (upsolve 534 Q2 this week)
- 🏆 LeetCode Weekly 526 (Sun 1 Nov): ✅ **Q1 solved solo, no AI** (4097, Accepted first try). Upsolve later, once the topics are learned: 4098 GCD-Connected Array (Medium, gcd + maths), 4099 Sort With Locked Indices (Medium, swaps/sorting), 4100 Even XOR Parity path (Hard, trees + bits)
- 🏆 **HackerRank Orchestrate (next edition): Sat 12 Dec 2026, 6 PM IST** (24 h, build an agent). Goal: **top 5%** (last time 55.6, rank 1195/4646). Train the weak parts: AI judge interview (8.7/30), chat transcript (3.7/10), code (14.7/30)
- 🧪 micro1 Eval Hackathon (HackerRank): open 30 Oct 12:45 PM → 9 Nov 10:45 AM IST, 2 questions (file upload + subjective). Finish **before 3 Nov** (vacation = phone only)
- 🟠 LeetCode: 1 problem every day from 2026-10-17 to 31 Dec 2027 (profile calendar streak). Try the Daily Question when it's Easy.
- 📄 Turn `notes.md` into a PDF cheat sheet at the end of the course
- 🟩 2027 GitHub contribution graph art: see [github-art-2027.md](github-art-2027.md)
