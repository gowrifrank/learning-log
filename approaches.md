# 💡 Approaches & Insights
> There's always more than one way to solve a problem. This file compares the ways I found (or could have found), explains what makes each one good or bad, and names the **patterns** I'll keep reusing.
>
> 🏷 Pattern names are in **bold caps**. Learn to spot them, because they show up in almost every program.

## 🧰 Pattern library (so far)
| Pattern | Idea | Where I used it |
|---|---|---|
| **ACCUMULATOR** | Start empty (`0`, `""`, `[]`) and add on every loop round | Sum 1–100, vowel counter, Print Function, even filter, 2011 |
| **FILTER** | Loop and keep only the items that pass an `if` | Even filter |
| **TWO POINTERS** | One position from the front, one from the back, moving towards each other | Palindrome method 2 |
| **BEST SO FAR** | Keep a variable holding the best value seen yet, and update it when something beats it | Second-highest (single pass), 4097 alternative, 2114 |
| **EARLY EXIT** | `break` as soon as you have the answer, so no wasted rounds | Second-highest (sorted, backwards), 1832 (`return False` at the first missing letter) |
| **NEIGHBOUR COMPARE** | In sorted data, compare each item with the one next to it | Second-highest (my idea) |
| **FLATTEN WITH ELIF** | Replace nested `if` inside `else` with an `elif` chain | Python If-Else |
| **GUARD CLAUSE** | Handle bad/empty input first with an early `return` | `average([])`, 1342 (`num == 0`) |
| **DRY** | Don't repeat yourself: compute once, reuse | `is_palindrome`, 1431 (`max` once) |
| **USE A BUILT-IN** | Before writing a loop, ask "Does Python already have a tool for this?" | Palindrome `[::-1]`, `sum()`, `max()` |
| **FLAG** | `ok = True` before a check loop; set `False` + `break` on failure; decide after the loop | Piling Up! |
| **TAKE FROM BOTH ENDS** | Each step, take from the left or right end (often the bigger one) | Piling Up! |
| **FIND THE BOTTLENECK** | Instead of simulating step by step, ask "what forces the count?" | 1689 (the biggest digit) |
| **DIGIT PEEL** | `n % 10` = the last digit, `n // 10` = drop it; repeat `while n > 0` | 1281 |
| **WALK FROM THE END** | Start at `len(s) - 1` and move left with `i -= 1`; stop as soon as you have the answer | 58 (best version) |
| **PAIRS** | `range(0, len(nums), 2)` visits every 2nd position; use `nums[i]` and `nums[i + 1]` together | 4097 (Weekly 526 Q1), 1470 |
| **GREEDY** | At every step, make the choice that's best right now (often after sorting) | 1561 (give Bob the smallest, take the pile just below Alice's), 1689 |
| **COUNT EACH SPOT'S SHARE** | Instead of listing every piece, work out how much each position adds and sum those | The Minion Game (pieces from position i = `len - i`) |
| **FIND THE START** | Only begin work where something starts (e.g. `num - 1` missing), so nothing is counted twice | 128 |
| **SET FOR FAST `in`** | Turn the list into a set when you'll ask "is x there?" many times | 128, 1832, No Idea!, 217 |
| **SORT FIRST** | Sorting puts the small and big items in known places, so the pattern becomes positions | 1561, 2160 |
| **XOR CANCEL** | `a ^ a = 0` and `a ^ 0 = a`, so XOR-ing every number together cancels every pair, leaving only the unpaired one | 136 |
| **STREAK COUNTER** | Count a run with `count += 1`, reset it to `0` when the run breaks, and keep a BEST SO FAR of the longest run | 485 |
| **PREFIX/SUFFIX PASS** | Build a left-to-right running total/product and a right-to-left running total/product in two separate single loops, then combine at each position — avoids an O(n²) nested loop | 238 |
| **ALL PAIRS (i < j)** | Nested loops over every two positions; `i < j` (filter, or inner loop starting at `i + 1`) counts each pair once and never pairs a position with itself | 1512 |
| **PARALLEL LISTS, SAME INDEX** | Two lists line up by position (item `i` of one goes with item `i` of the other); loop over `range(len(a))` and use `a[i]` and `b[i]` together | 1450 |
| **LOOP TO THE LONGER, GUARD EACH SIDE** | When two sequences have different lengths, loop to the longer one and check `if i < len(a)` for each sequence on its own (or loop to the shorter and slice the leftover after the loop with `s[shorter:]`) | 1768 |
| **WRITE POINTER** | One pointer reads every item, a second pointer says where the next *kept* item is written; the gap between them is the junk you are dropping | 283 (push the zeros back, O(n), O(1) space) |

## ⚖️ How to judge an approach
1. **Correct?** Does it handle the tricky inputs (duplicates, uppercase, empty, the smallest and largest values)?
2. **Readable?** Could someone else (or me in a month) understand it quickly?
3. **Efficient?** How much work does it do? Going through the list **once** beats **sorting** it, and sorting beats going through it **many times**. This only matters for big data, but it's good to start noticing.

Usually: **correct first, readable second, fast third.**

---

## 🥈 Second-highest score (Day 05 bonus / HackerRank Runner-Up)
The trap: `[95, 95, 88]` should give **88**, not 95.

### A. Sort, take position `-2` ❌
```python
scores.sort()
second = scores[-2]
```
Short, but **wrong with duplicates** of the max. My first version.

### B. Sort, walk backwards, stop where the value changes ✅ (my idea)
```python
scores.sort()
second_best = max(scores)
for i in range(len(scores) - 1, 0, -1):
    if scores[i] > scores[i - 1]:
        second_best = scores[i - 1]
        break
```
**Why it's smart:** after sorting, all copies of the max **sit next to each other** at the end. So the first place (from the back) where a value is **bigger than its left neighbour** is exactly where the max ends, and that neighbour is the answer. It uses a **property of sorted data** instead of brute force. That's **NEIGHBOUR COMPARE** + **EARLY EXIT**.

**Subtle catch I found 🔍:** with `range(len(scores) - 1, -1, -1)` the loop reaches `i = 0`, and `scores[0 - 1]` = `scores[-1]` = the **last** item. Python wraps around silently instead of crashing! It happened to be harmless here, but stopping at `0` (`range(len(scores) - 1, 0, -1)`) is safer, because `i - 1` is then always a real position.

**Cost:** sorting is the expensive part.

### C. Remove the max, then take max of the rest ✅ (FILTER)
```python
top = max(scores)
rest = []
for s in scores:
    if s != top:
        rest.append(s)
second = max(rest)
```
**Easiest to read**: it says exactly what it means. It goes through the list 3 times (`max`, the loop, `max` again), but that's still fine.

### D. One pass, track the top two ✅ (BEST SO FAR), the "pro" answer
```python
best = None
second = None
for s in scores:
    if best is None or s > best:
        second = best       # old best gets pushed down to second
        best = s
    elif s != best and (second is None or s > second):
        second = s
```
**Most efficient:** it looks at each score **once**, with no sorting. This is the classic interview answer. It's harder to get right, though: notice `second = best` must happen **before** `best = s`.

### E. Remove duplicates with `set` ✅ (coming soon)
```python
second = sorted(set(scores))[-2]
```
A `set` keeps only unique values: `set([95, 95, 88])` → `{88, 95}`. It's one line, and you'll learn it in a later lesson.

### 🏁 Verdict
| | Correct | Readable | Efficient |
|---|---|---|---|
| A. sort + `[-2]` | ❌ | ⭐⭐⭐ | ⭐⭐ |
| B. sort + backwards (mine) | ✅ | ⭐⭐ | ⭐⭐ |
| C. filter out max | ✅ | ⭐⭐⭐ | ⭐⭐ |
| D. one pass, top two | ✅ | ⭐ | ⭐⭐⭐ |
| E. `set` | ✅ | ⭐⭐⭐ | ⭐⭐ |

**For HackerRank:** any of B, C, D or E passes. **For interviews:** know D.

### ✅ My HackerRank submission (2026-10-15), approach B
```python
arr = list(map(int, input().split()))
arr.sort()
runner_up = max(arr)
for i in range(len(arr) - 1, 0, -1):   # stops at 1, so arr[i-1] never wraps around
    if arr[i-1] < arr[i]:
        runner_up = arr[i-1]
        break                            # EARLY EXIT: first step-down from the right
print(runner_up)
```
**Insight:** forgetting `break` turned "first match" into "**last** match" (`[2, 3, 5, 6, 6]` gave 2 instead of 5). **`break` is part of the logic, not an optional speed-up.**

---

## 🧩 Day 06 functions: shorter and safer versions
| Function | Mine | Better / alternative | Why |
|---|---|---|---|
| `is_even` | `if ...: return True` / `return False` | `return n % 2 == 0` | the comparison already **is** True/False |
| `is_palindrome` | `word.lower() == word[::-1].lower()` | `w = word.lower()` then `return w == w[::-1]` | lowercase once and reuse it (**DON'T REPEAT YOURSELF**) |
| `count_vowels` | ACCUMULATOR loop ✅ | `sum(1 for ch in text.lower() if ch in "aeiou")` (coming soon) | one-liner, same idea |
| `second_highest` | sort + walk back + `return` inside the loop | add `scores = sorted(scores)` + `return` **after** the loop too | no side effect on the caller's list, and it handles `[5, 5]` |
| `average` | `return sum(numbers) / len(numbers)` ✅ | `if not numbers: return 0` first | **GUARD CLAUSE**: handle empty input before it crashes |
| `grade` | early returns with `>=` ✅ | drop the `91 >=` (earlier returns already handled 90+) | each `if` can **assume** the earlier ones failed |

**New patterns:**
- **GUARD CLAUSE:** check bad or edge input at the **top** of a function and `return` early (`if not numbers: return 0`).
- **DON'T REPEAT YOURSELF (DRY):** if you write the same thing twice (`.lower()` twice), store it once.
- **NO SURPRISE SIDE EFFECTS:** a function shouldn't change the caller's data unless that's its job. Use `sorted()` (a copy) rather than `.sort()` on a parameter.

**`return` inside a loop = EARLY EXIT for functions.** It stops the loop *and* the function in one go, so `break` after it is dead code.

---

## 📅 Leap year (HackerRank: Write a function)
Rules: divisible by 4 → leap, **unless** divisible by 100 → not, **unless** divisible by 400 → leap.

### A. Mine (submitted from my phone ✅)
```python
if year % 100 == 0 and year % 400 != 0:
    return leap                    # False: centuries like 1900
elif year % 4 == 0 or year % 400 == 0:
    leap = True
return leap
```
Handles the special case **first** (a GUARD CLAUSE), smart! Small things: `or year % 400 == 0` is extra, because anything divisible by 400 is also divisible by 4. And it mixes two styles (early `return` + setting `leap`).

### B. Most specific rule first, early returns only
```python
if year % 400 == 0:
    return True
if year % 100 == 0:
    return False
return year % 4 == 0
```
Reads exactly like the rules, from the most specific to the most general.

### C. One line of boolean logic
```python
return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```
Shortest, but hardest to read. Python's own `calendar.isleap()` uses this one.

**Insight:** when rules have exceptions ("unless..."), check the **most specific exception first**. Always test the tricky years: **2000** (400 rule), **1900** and **2100** (100 rule).

---

## 🟠 LeetCode 1929: Concatenation of Array
| Version | Code | Notes |
|---|---|---|
| Mine ✅ (BUILD A LIST) | `while count < 2:` → `for i in nums: ans.append(i)` | clear; good list practice |
| Join with `+` | `return nums + nums` | one built-in operation, faster in practice |
| Repeat with `*` | `return nums * 2` | `[1, 2] * 2` → `[1, 2, 1, 2]` |

**Insights:**
- LeetCode's "Beats X%" for 0 ms vs 1 ms is **timer noise**. Resubmitting can change it. Don't chase it on tiny problems.
- All three are **O(n)**: the work grows in proportion to the list size. Real speed-ups come from doing *less work* (like Gauss's formula), not from shaving milliseconds.
- **USE A BUILT-IN** again: Python's `+`/`*` on lists run inside Python's fast core, while a loop runs step by step.

---

## 🥉 Nested Lists (HackerRank): second-lowest with names
**Mine ✅ (5 STEPS):** build `[name, score]` pairs → sorted scores → the first score bigger than the lowest (NEIGHBOUR idea, EARLY EXIT) → FILTER the names with that score → sort and print.
**Alternatives (coming soon):**
- `second = sorted(set(scores))[1]`: `set` removes duplicates, then take position 1
- a list comprehension for the FILTER: `names = sorted([n for n, s in students if s == second])`

**Insight:** the hard part wasn't the logic, it was **translating** it. Splitting into STEP comments and checking each step's data shape with `print()` turned panic into 5 small wins.

---

## 🟠 LeetCode 1480: Running Sum of 1d Array
⚓ *Port: containers loaded per hour `[3, 1, 2, 10, 1]` → running total `[3, 4, 6, 16, 17]`.*

| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | `total` + `if len(output) == 0: total = value` / `else: total += value` | works! But the `if` isn't needed: `total` starts at 0, so `0 + value` already handles round 1 |
| **Cleanest (ACCUMULATOR)** | `total = 0` → `for value in nums: total += value; output.append(total)` | no special first case, 4 lines |
| Look back | `output.append(output[-1] + value)` (after the first item) | uses `[-1]` = "last item so far" |
| **In place** | `for i in range(1, len(nums)): nums[i] += nums[i - 1]` | changes `nums` itself, so no extra list (less memory). Positions are actually needed here! |
| Built-in (coming soon) | `list(itertools.accumulate(nums))` | Python already has it |

**Insights:**
- If a special case (`if first round`) does the same thing the general case would do, **delete it**. Choosing a good starting value (`total = 0`) removes special cases.
- The in-place version is the first time **positions** are the right tool: you need `nums[i - 1]`, the item *before* this one.
- All versions are **O(n)**. The in-place one uses less extra memory.

---

## 🟠 LeetCode 1108: Defanging an IP Address
⚓ *Port: write a crane controller's address `"192.168.1.10"` safely as `"192[.]168[.]1[.]10"`.*

| Version | Code | Notes |
|---|---|---|
| Mine ✅ (string ACCUMULATOR) | loop over `ch`, add `"[.]"` or `ch` to `output` | built from scratch, great practice! |
| **Built-in (best)** | `return address.replace(".", "[.]")` | one line, the method made for this (Day 04 **USE A BUILT-IN**) |
| Split + join | `return "[.]".join(address.split("."))` | split on dots → `["192", "168", "1", "10"]` → glue back with `"[.]"` |
| List + join (pro habit) | collect pieces in a list, then `"".join(pieces)` | faster for very long strings: `+` on strings makes a brand-new string every round |

**Insights:**
- Strings **can't be changed**, so `output = output + ch` creates a *new* string each round. Fine for an IP address; for huge texts, building a list and `"".join()`-ing it once is the faster habit.
- `.split(x)` and `x.join(...)` are **opposites**: one cuts at `x`, the other glues with `x`.
- Saved to `leetcode/2026-10-20_1108_defanging_ip.py`, the first file in the solution library 📚

---

## 🟠 LeetCode 344: Reverse String (in place)
| Version | Code | Notes |
|---|---|---|
| Mine ✅ (TWO POINTERS + temp) | `swap = s[first]` → `s[first] = s[last]` → `s[last] = swap`, then move pointers | the classic swap (it's how you'd write it in C++) |
| Tuple swap | `s[first], s[last] = s[last], s[first]` | Python evaluates the right side first, so no temp variable is needed |
| Built-in | `s.reverse()` | in place, one line (like `.sort()`: changes the list, returns None) |
| Slice assignment | `s[:] = s[::-1]` | `s[:] =` replaces the *contents* of the same list |
| ❌ Trap | `s = s[::-1]` | only makes the local name `s` point to a NEW list. LeetCode's list is untouched! |

**Insights:**
- **In place** = change the existing list (the bookshelf), not build a new one. TWO POINTERS does this with O(1) extra memory.
- Two pointers only needs **half** the list: n/2 swaps.
- `s = ...` rebinds a *name*; `s[:] = ...` or `s[i] = ...` changes the *list itself*. That's the difference between a new shelf and rearranging the same shelf.

---

## 🔥 HackerRank: Lists (command processor)
| Version | Idea | Notes |
|---|---|---|
| Mine ✅ | one function per command + an `if/elif` chain on `parts[0]` | clear structure, like a real command processor |
| Shorter | call the list methods directly in the `if/elif` (`lst.append(int(parts[1]))`) | the wrappers are optional, since methods change the list in place |
| Dispatch dict (coming soon) | `{"append": lst.append, ...}`, then look up the command and call it | no long `if/elif` chain, and new commands are one line |

**Insights:**
- `.split()` gives text, so numbers need `int()` before `insert`, `remove` or `append`.
- Don't hand-write `insert`/`remove`: the built-ins already handle shifting and edge cases (USE A BUILT-IN).
- Never change a list (`.remove`) while a `for` loop walks over it, because items get skipped.

---

## 🟠 LeetCode 2149: Rearrange Array Elements by Sign (first Medium)
| Version | Idea | Notes |
|---|---|---|
| Try 1 ❌ | one loop over **all** positions `l`; even → `positives[l]`, odd → `negatives[l]` | IndexError: `l` goes 0–5, the small lists only have 0–2 |
| Fix A | same loop, but use `positives[l // 2]` / `negatives[l // 2]` | `//` turns 0,1,2,3,4,5 into 0,0,1,1,2,2 |
| Mine ✅ (Fix B) | loop over the **small** list's positions, append **two** per round | no `if/else` needed, so it's the simplest |
| Pre-sized (later) | `result = [0] * len(nums)`; positives go to slots 0,2,4… and negatives to 1,3,5… | one pass, two "write pointers" |

**Insight:** when two lists move at **different speeds** (the result grows 2 per step, each input list 1), give each its own counter, or loop over the slower one.

### Fix A in code: keep my first idea, convert the position with `//`
```python
for l in range(len(nums)):              # l = 0, 1, 2, 3, 4, 5 (big list)
    if l % 2 == 0:
        result.append(positives[l // 2])   # 0//2=0, 2//2=1, 4//2=2
    else:
        result.append(negatives[l // 2])   # 1//2=0, 3//2=1, 5//2=2
```
| `l` | even/odd | `l // 2` | appends |
|---|---|---|---|
| 0 | even | 0 | `positives[0]` = 3 |
| 1 | odd | 0 | `negatives[0]` = -2 |
| 2 | even | 1 | `positives[1]` = 1 |
| 3 | odd | 1 | `negatives[1]` = -5 |
| 4 | even | 2 | `positives[2]` = 2 |
| 5 | odd | 2 | `negatives[2]` = -4 |

Works, but needs `if/else` and a maths trick. My version (2 appends per round) says the same thing more plainly.

### Pre-sized with two write pointers: one pass, no extra lists
Instead of building `positives` and `negatives` first, **make the answer list full-size from the start** and drop each number straight into its slot:
- Positives always go to the **even** slots: 0, 2, 4…
- Negatives always go to the **odd** slots: 1, 3, 5…
```python
result = [0] * len(nums)     # [0, 0, 0, 0, 0, 0]: 6 empty slots
pos = 0                      # next free slot for a positive
neg = 1                      # next free slot for a negative
for num in nums:             # items are fine here
    if num > 0:
        result[pos] = num    # fill the slot (allowed: the slot already exists)
        pos += 2             # jump to the next even slot
    else:
        result[neg] = num
        neg += 2             # jump to the next odd slot
return result
```
| `num` | goes to | `result` after | `pos` / `neg` after |
|---|---|---|---|
| 3 | slot 0 | `[3, 0, 0, 0, 0, 0]` | 2 / 1 |
| 1 | slot 2 | `[3, 0, 1, 0, 0, 0]` | 4 / 1 |
| -2 | slot 1 | `[3, -2, 1, 0, 0, 0]` | 4 / 3 |
| -5 | slot 3 | `[3, -2, 1, -5, 0, 0]` | 4 / 5 |
| 2 | slot 4 | `[3, -2, 1, -5, 2, 0]` | 6 / 5 |
| -4 | slot 5 | `[3, -2, 1, -5, 2, -4]` | 6 / 7 |

**Why it's "better":** one loop instead of two, and no helper lists. **Why mine is fine:** at this size the difference doesn't matter, and mine is easier to read.
**New ideas here:**
- `[0] * n` makes a list with n slots, so `result[i] = ...` works (compare Day 05: `ans[0] = 5` on an empty list ❌).
- A **write pointer** is a position that jumps forward by its own rule (`+= 2`), separate from the loop. It's like TWO POINTERS from LeetCode 344, but used for *writing* instead of *swapping*.

---

## 🔥 HackerRank: The Captain's Room
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (27 Nov) | dictionary count → print the room with count 1 | My own idea. COUNTING |
| Two sets | new → `seen`, again → `repeated`; answer `seen - repeated` | Sets only |
| Maths | `(k * sum(set(nums)) - sum(nums)) // (k - 1)` | Needs `int`; no loop of your own |

**Insight:** a set remembers *whether*, a dictionary remembers *how many*.

## 🟢 LeetCode 2215: Find the Difference of Two Arrays
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (25 Nov) | `set1 = set(nums1)`, `set2 = set(nums2)`, append `list(set1 - set2)` and `list(set2 - set1)` | Day 08 Ex 5 again |
| One line | `return [list(set1 - set2), list(set2 - set1)]` | Build the outer list directly |
| Loop + `not in` | `[x for x in set1 if x not in set2]` | What `-` does for you |

**Insight:** `-` = one circle minus the overlap; `^` = both circles minus the overlap. Do the maths in **one** place: plain sets first, then combine.

## 🟢 LeetCode 217: Contains Duplicate (Day 08 bonus)
| Version | Code idea | Notes |
|---|---|---|
| Mine, Way 2 ✅ (24 Nov) | `newset = set(nums)`, then `if len(nums) == len(newset): return False / else: return True` | Came to me first. Always builds the whole set |
| One line | `return len(nums) != len(set(nums))` | `if X: return True / else: return False` is just `return X` |
| Mine, Way 1 ✅ submitted | `seen = set()` → `for number in nums:` → `in seen` → `return True`, else `.add` → **after** the loop `return False` | Stops at the first repeat (EARLY EXIT). Day 08 Ex 6 with `return` |
| Way 3: sort + neighbours | `nums.sort()`, then `nums[i] == nums[i - 1]` for `i` from 1 | No set needed (NEIGHBOUR COMPARE), but sorting is slower and changes the list |

**Insight:** my first loop draft mixed **all three** ideas (`sort` + a safety check + a set). Pick one method and only keep the lines it needs. `return False` goes **after** the loop, because "no repeats" is only true once every number has been checked.

## 🔥 HackerRank: No Idea! (Medium)
| Version | Code idea | Notes |
|---|---|---|
| `if` + `else` ❌ | `+1` if in A, else `-1` | Passes the sample by luck. A number in **neither** set wrongly loses a point |
| Mine ✅ (23 Nov) | A and B as **sets**, loop the array: `if value in A: +1` · `elif value in B: -1` | Everything stays text, no `int()` needed. 50/50 |
| A and B as **lists** | same loop, but `A = input().split()` | Correct answers, but each `in` scans the whole list: 100,000 × 100,000 checks → timeouts |
| One line with `sum` | `sum((v in A) - (v in B) for v in inputlist)` | `True` counts as 1, `False` as 0. Clever, for later |

**Insight:** count the cases before writing `else`. Here there are **three** (A, B, neither), so `else` (which means "everything left over") would lump two of them together. When the sample passes, invent an input for the case it doesn't show (here, a number in neither set).

```python
"5" in {"5", "7"}   # True:  text vs text
"5" in {5, 7}       # False: text 5 is not the number 5, so keep everything the same type
```

## 🟠 LeetCode 2785: Sort Vowels in a String (Medium)
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (23 Nov) | collect vowels → `.sort()` → `list(s)` → walk positions, vowel spot gets `stringlist[i]`, `i += 1` → `"".join` | Own code from the STEP skeleton. 78 ms |
| Sorted list straight away | `vowels = sorted(ch for ch in s if ch in "aeiouAEIOU")` | `sorted()` takes the letters and gives back a sorted **list** in one line |
| `iter` + `next` | `it = iter(vowels)` then `next(it)` at each vowel spot | Python hands out "the next one" for you, so no counter. New tool, for later |

**Insight:** the same CONVERT → CHANGE → CONVERT BACK as Mutations and 1528, plus the "next one" counter from 1561. Consonants never move, so only the vowel **spots** matter.

```python
pets = ['c', 'a', 't']
str(pets)        # "['c', 'a', 't']"  the printout of the list, brackets and all ❌
"".join(pets)    # "cat"              the letters glued together ✅
```

## 🏆 LeetCode 4120: Count Dominant Elements (Weekly Contest 529, Q1)
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (22 Nov, solo in the contest) | loop the positions; 3 cases: first, last, middle; middle uses `2 * x >= left + right` | Doubling both sides avoids decimals. Works, but the `len == 1` check runs inside the loop |
| GUARD CLAUSE first | `if len(nums) == 1: return 1` **before** the loop, then the same 3 cases | Handle the odd case once, then the loop only does normal work |
| Average with `/` | middle: `nums[i] >= (nums[i-1] + nums[i+1]) / 2` | Also correct (Python's `/` gives a decimal). Mine is the classic "no decimals" trick |

## 🏆 LeetCode 4116: Assign Umbrella on Rainy Days (Biweekly Contest 196, Q1)
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (21 Nov, solo in the contest) | per day: `alice_needs` / `bob_needs` as True/False → both: fewer gets it (`alice <= bob` → Alice), else whoever needs it, else "None" | Guard `day < len(rain) - 1` comes **first**, so `rain[day + 1]` can't go past the end |
| Fewer branches | `if alice_needs and alice <= bob: Alice` → `elif bob_needs: Bob` → `else: None` | Works because Alice needing it means Bob needs it too |

**Insight (SHORT-CIRCUIT `and`):** `a and b` stops at the first False, so put the **safety check first** (`i < len(x) - 1 and x[i + 1] ...`). That's how you peek at a neighbour without an IndexError.

## 🟠 LeetCode 128: Longest Consecutive Sequence (Medium)
| Version | Code idea | Notes |
|---|---|---|
| My first try ❌ | `set(nums)`, start at `min(nums)`, count up while the next number is in the set | Right counting idea, wrong start: only the run from the smallest number is checked. `[1, 2, 10, 11, 12]` → 2 (answer 3). `min([])` crashes |
| Given ✅ (19 Nov, off day) | loop the **set**; only if `num - 1 not in newset` (a start), walk up with `while`; BEST SO FAR | Each run is walked once, from its start → O(n). 🔁 Redo solo |
| Sort first | `sorted(set(nums))`, then NEIGHBOUR COMPARE: if `x == previous + 1` grow the run, else restart at 1 | Easier to picture, but sorting breaks the "O(n)" rule (it's O(n log n)). Still accepted in practice |
| Check every number as a start ❌ | walk up from **every** number, no start rule | Right answer, but runs get counted again and again → too slow for 100,000 numbers |

**Insight (FIND THE START):** a number starts a run when **the number before it is missing**, like being first in a queue when nobody stands in front of you. Checking that first means each run is counted once. A set makes the "is it there?" check instant. **A set has no order**, and small numbers only look sorted by luck (`{1, 2, 3, 100, 4, 200}`).

## 🔥 HackerRank: The Minion Game (Medium)
| Version | Code idea | Notes |
|---|---|---|
| Build every piece (brute force) ❌ | two loops make every substring, then count how often each appears | Matches HackerRank's picture, but far too slow for 1,000,000 letters (millions of millions of pieces) |
| Mine ✅ (18 Nov) | `multiplier = len(string)`, loop the positions, add `multiplier` to Kevin (vowel) or Stuart, then `multiplier -= 1` | My own countdown: the multiplier **is** "letters left". About 0.1 s for 1,000,000 letters |
| `len - i` | `points = len(string) - i` inside `for i in range(len(string))` | Same thing without the extra variable |
| `enumerate` | `for i, ch in enumerate(string):` gives the position **and** the letter together | Removes the `string[i]` look-up. New tool, coming soon |

**Insight (COUNT EACH SPOT'S SHARE):** HackerRank counts **by piece** ("`ANA` appears twice"). I count **by starting spot** ("3 pieces start at this A"). It's the same ticks, read in the other direction, and each spot's share is just "letters from here to the end". When counting things one by one is too slow, ask "**how much does each position add?**"

```python
# The `or` trap
ch = "B"
ch != 'a' or 'e'        # Python reads (ch != 'a') or ('e') → 'e' counts as True → ALWAYS True
ch not in "AEIOU"       # ✅ "is not a vowel"
```

## 🟠 LeetCode 1561: Maximum Number of Coins You Can Get (Medium)
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (18 Nov) | `piles.sort()` → start at position `n = len // 3` → `while` n rounds: add `piles[indicator]`, `indicator += 2` | Own code after finding the pattern on paper. 74 ms. Walks **up** (4 → 6 → 8); the story goes down (8 → 6 → 4), but it's the same piles |
| `for` + `range` with a step | `for i in range(n, len(piles), 2): total += piles[i]` | Same jumps, but `range` does the counting for me, so there's no `count` or `rangef` |
| Slice one-liner | `piles.sort()` then `return sum(piles[len(piles)//3::2])` | `[start::2]` = from position n to the end, every 2nd item. USE A BUILT-IN: `sum()` |
| From the top (the story's order) | sort, then take `piles[-2]`, `piles[-4]`, ... n times | Same answer. It follows the game literally: Alice takes the top and I take the one below it |

**Insight (GREEDY):** *I* make the groups of 3, so I can't just let Alice take 9, 8, 7 (that gives me 6 + 5 + 4 = 15, legal but not the max). Bob always takes the smallest pile in a group, so give him the n smallest. Alice always takes the biggest, so I can never have the 9, but I can make sure my pile is the **8** right below it. Doing the best thing at every step is called a **greedy** strategy. The word "**maximum**" in the question is the clue that there are many legal answers and I need the best one.

```python
nums = [3, 1, 2]
sorted(nums)        # returns a NEW sorted list... thrown away, nums is still [3, 1, 2]
nums = sorted(nums) # ✅ catch the result
nums.sort()         # ✅ or sort the list itself (in place, returns None)
```

## 🔥 HackerRank: Mutations
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (17 Nov): list | `list(string)` → change `[position]` → `"".join(...)` | CONVERT → CHANGE → CONVERT BACK. Strings are **immutable**, lists are **mutable**. The problem text showed this way |
| Slices (🧠 my challenge) | (part **before** `position`) + `character` + (part **after** `position`) | One line, no list. *Fill in my own version here once I've solved it* |

**Words:** **iterable** = anything a `for` loop can walk through (str, list, tuple, set, dict, range). **Immutable** = can't be changed after it's made (str, tuple, int). **Mutable** = can be changed in place (list, dict, set).

## 🟠 LeetCode 151: Reverse Words in a String (Medium)
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (17 Nov) | `words = s.split()` → `words[::-1]` → `" ".join(...)` | `split()` with **no argument** throws away every extra space, so the hard part of this Medium disappears. 0 ms |
| One-liner | `return " ".join(s.split()[::-1])` | The same three steps chained, read from the inside out |
| `reversed()` | `return " ".join(reversed(s.split()))` | `reversed()` walks the list backwards without making a reversed copy first |
| By hand (interview version) | WALK FROM THE END: skip spaces, find where each word starts, cut it out with a slice, collect the words | What an interviewer asks for when they say "no `split`". The same idea as 58 Length of Last Word, repeated for every word |

```python
# A slice has 3 slots: [start : stop : step]
w = ['a', 'b', 'c', 'd']
w[4:-1]     # []: start 4, stop 3, but the step is +1 (forward), so it can never get there
w[::-1]     # ['d', 'c', 'b', 'a']: step -1 = walk backwards over everything
```

## 🔥 HackerRank: String Split and Join
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (16 Nov, first try) | `line = line.split(" ")` → `line = "-".join(line)` → `return line` | Right first time. Tip: call the list `words`, because after `split` it isn't a "line" any more |
| One-liner | `return "-".join(line.split())` | The same SPLIT → JOIN chained. `split()` with no argument also copes with double spaces |
| Best for this task: `replace` | `return line.replace(" ", "-")` | Swap every space for a hyphen directly. No list needed (USE A BUILT-IN, as in 1678) |

```python
# split + join = take apart, then glue back with NEW glue
"a b c".split()                # ['a', 'b', 'c']
"-".join(["a", "b", "c"])      # 'a-b-c'
"a b c".replace(" ", "-")      # 'a-b-c' (the same result in one step)
```

## 🟢 LeetCode 2160: Minimum Sum of Four Digit Number After Splitting Digits
| Version | Code idea | Notes |
|---|---|---|
| Sort + glue text ✅ (given by Claude, 🔁 redo solo) | `d = sorted(str(num))` → `int(d[0] + d[2]) + int(d[1] + d[3])` | Two 2-digit numbers always beat a 3+1 split. The tens place counts 10×, so the two **smallest** digits go there |
| Sort + maths | `d = sorted(int(c) for c in str(num))` → `(d[0] + d[1]) * 10 + d[2] + d[3]` | The same idea written as place values: tens digits × 10, plus the ones digits |
| Try every split | try every order of the 4 digits and every cut, keep the smallest sum | Brute force (BEST SO FAR). Fine for 4 digits, and a good way to **check** the clever answer |

```python
# Adding text glues it, adding numbers sums it
"2" + "3"          # '23'
int("2" + "3")     # 23
2 + 3              # 5
sorted("2932")     # ['2', '2', '3', '9']: sorted() on text gives a list of characters
```

## 🟢 LeetCode 1295: Find Numbers with Even Number of Digits
| Version | Code idea | Notes |
|---|---|---|
| Text length ✅ (given by Claude, 🔁 redo solo) | `if len(str(num)) % 2 == 0: count += 1` | Turn the number into text and its length is the number of digits. COUNTING + an even check with `% 2` |
| DIGIT PEEL | `while num > 0: num //= 10; digits += 1` → check `digits % 2 == 0` | No text at all: chop off one digit at a time and count the chops (the same idea as 1281) |
| Know the ranges | even digits = `10–99`, `1000–9999` or `100000` | Works only because the problem limits numbers to 1–100,000. Fast, but a "trick" answer |

```python
# Two ways to count digits
len(str(7896))      # 4: as text, then its length
n, d = 7896, 0
while n > 0:
    n //= 10        # 789 → 78 → 7 → 0
    d += 1          # d ends at 4
```

## 🟢 LeetCode 1528: Shuffle String
| Version | Code idea | Notes |
|---|---|---|
| Pre-sized list ✅ (given by Claude, 🔁 redo solo) | `result = [""] * len(s)` → `result[indices[i]] = s[i]` → `"".join(result)` | Make empty slots first, then drop each letter straight into its slot. One pass. The same idea as the pre-sized list in 2149 |
| Search for each slot | for each slot `j`: find which `i` has `indices[i] == j` → take `s[i]` | Works, but it searches the list once per slot (n × n) |
| Sort the pairs | `"".join(c for _, c in sorted(zip(indices, s)))` | Pair each slot number with its letter, sort by slot number, keep the letters. Uses `zip` (coming later) |

```python
# Strings can't be changed by position, but lists can
word = "abc"
word[0] = "z"            # ❌ TypeError: 'str' object does not support item assignment
letters = ["a", "b", "c"]
letters[0] = "z"         # ✅ ['z', 'b', 'c']
"".join(letters)         # 'zbc'
```

## 🟢 LeetCode 1365: How Many Numbers Are Smaller Than the Current Number
| Version | Code idea | Notes |
|---|---|---|
| Loop in a loop ✅ (given by Claude, 🔁 redo solo) | for each `x`: `count = 0` → for each `y`: `if y < x: count += 1` → `append(count)` | Simple and clear. But it does n × n comparisons: 500 numbers = 250,000 checks |
| Sort + `index` | `s = sorted(nums)` → `[s.index(x) for x in nums]` | In sorted order, a number's **first position** = how many numbers are smaller than it. Shorter, and fine at this size |
| Best: counting array | count how many times each value 0–100 appears, add the counts up as you go, then read off the answer for each number | No comparisons at all. The trick works because the values are small (0–100) |

```python
# Sorted order tells you "how many are smaller"
s = sorted([8, 1, 2, 2, 3])   # [1, 2, 2, 3, 8]
s.index(3)                     # 3: three numbers (1, 2, 2) are smaller than 3
s.index(2)                     # 1: index() finds the FIRST 2, so only the 1 counts
```

## 🟢 LeetCode 1816: Truncate Sentence
| Version | Code idea | Notes |
|---|---|---|
| STEP skeleton ✅ (given by Claude, 🔁 redo solo) | `words = s.split()` → `first_k = words[:k]` → `return " ".join(first_k)` | SPLIT → SLICE → JOIN: turn text into a list, cut the list, turn it back into text |
| One-liner | `return " ".join(s.split()[:k])` | The same three steps chained, read from the inside out |
| Count spaces | walk through `s`; count spaces; when the count reaches `k`, `return s[:i]`; after the loop, `return s` | No list at all: the k-th space is exactly where the answer ends (EARLY EXIT) |

```python
# join is split backwards: the GLUE comes first, the LIST goes inside
"a b c".split()              # ['a', 'b', 'c']
" ".join(['a', 'b', 'c'])    # 'a b c'
```

## 🟢 LeetCode 2114: Maximum Number of Words Found in Sentences
| Version | Code idea | Notes |
|---|---|---|
| **Mine, solo redo ✅ (16 Nov)** | `count = sentence.count(" ")` → BEST SO FAR on the spaces → `return best + 1` | My own idea: words = spaces + 1, and the `+ 1` goes **once** at the end, because adding 1 to every count doesn't change which one is biggest. 0 ms |
| STEP skeleton ✅ (given by Claude on 10 Nov) | `best = 0` → loop → `count = len(sentence.split())` → `if count > best: best = count` → `return best` after the loop | BEST SO FAR: the same shape as finding the biggest number, but each "number" is a word count |
| `max()` built-in | `return max(len(s.split()) for s in sentences)` | USE A BUILT-IN: `max()` does the BEST SO FAR loop for you |
| Count the spaces | `return max(s.count(" ") + 1 for s in sentences)` | The problem promises exactly one space between words, so words = spaces + 1. It doesn't build a list of words, so it's a little faster |

```python
# split() works on ONE string, not on a list
"i love tea".split()        # ['i', 'love', 'tea']
["i love", "tea"].split()   # ❌ AttributeError: 'list' object has no attribute 'split'
```

## 🟢 LeetCode 1832: Check if the Sentence Is Pangram
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | loop over `"abc...z"` → `if letter not in sentence: return False` → after the loop `return True` | **Flipped the question**: instead of "which letters does the sentence have?", ask "is any letter missing?". One missing letter is enough to answer, so EARLY EXIT. `return True` sits **after** the loop, because only a full loop with no misses proves it |
| Built-in alphabet | `import string` → loop over `string.ascii_lowercase` | Same as mine, but Python already has the 26 letters, so you can't make a typo (USE A BUILT-IN) |
| `all()` | `return all(letter in sentence for letter in letters)` | `all()` is True only when **every** check is True, and it stops at the first False (the same EARLY EXIT, built in) |
| Best: set (Day 08) | `return len(set(sentence)) == 26` | A **set** keeps only one copy of each item. The sentence is only lowercase letters, so 26 different ones = every letter |

```python
# Where does "return True" go?
for letter in letters:
    if letter not in sentence:
        return False
    return True      # ❌ inside the loop: stops after checking only "a"
return True          # ✅ after the loop: reached only if nothing was missing
```

## 🟢 LeetCode 1678: Goal Parser Interpretation
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | `command = command.replace("()", "o")` → `command = command.replace("(al)", "al")` → return | Clear and correct. Saves each new string back, because strings can't change |
| Chained | `return command.replace("()", "o").replace("(al)", "al")` | The same two swaps in one line: the second `.replace()` works on the result of the first |
| Loop and look ahead | walk with `i`: `"G"` → add `G`, move 1 · `"("` + `")"` → add `o`, move 2 · otherwise add `al`, move 4 | How you'd do it without `.replace()`: look at `command[i]` and the next character. Good practice for `while` + indexes |

```python
# Strings can't change: .replace() gives back a NEW string
s = "G()"
s.replace("()", "o")        # ❌ the result is thrown away; s is still "G()"
s = s.replace("()", "o")    # ✅ s is now "Go"
```

## 🟢 LeetCode 1431: Kids With the Greatest Number of Candies
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | loop → `if candy + extraCandies >= max(candies):` → `append(True)` else `append(False)` | First try, 0 ms. But `max(candies)` is recalculated in **every** round: 100 kids = 100 scans of the list |
| Max once (DRY) | `biggest = max(candies)` **before** the loop, then compare with `biggest` | Same answer, and the list is scanned once instead of n times |
| Append the comparison | `result.append(candy + extraCandies >= biggest)` | A comparison already **is** `True` or `False`, so no `if/else` is needed |
| Best: one-liner | `return [c + extraCandies >= biggest for c in candies]` | A list comprehension (coming in a later lesson): builds the whole list in one line |

```python
# A comparison gives back a bool by itself:
5 + 3 >= 5      # True
1 + 3 >= 5      # False
# so:  if cond: append(True) else: append(False)   ==   append(cond)
```

## 🟢 LeetCode 1470: Shuffle the Array
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | `for i in range(n):` → `append(nums[i])` → `append(nums[n + i])` | PAIRS: the x sits at `i`, its partner y sits at `i + n`. Fixed `range(0, j * 2)`, which ran 6 rounds and caused an IndexError |
| `zip` the halves | `for x, y in zip(nums[:n], nums[n:]): result += [x, y]` | `nums[:n]` = all the x's, `nums[n:]` = all the y's; `zip` pairs them up |
| Slice assignment | `result = [0] * (2 * n)` → `result[::2] = nums[:n]` → `result[1::2] = nums[n:]` | Fills the even positions with x's and the odd ones with y's. No loop at all, but tricky to read |

```python
# Why range(n), not range(2 * n)? Each round adds TWO numbers.
# n = 3 → 3 rounds × 2 appends = 6 numbers ✅
# range(6) → round i = 3 asks for nums[3 + 3] = nums[6] → IndexError (the last position is 5)
```

## 🟢 LeetCode 2011: Final Value of Variable After Performing Operations
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | ACCUMULATOR: `x = 0`, then `if op == "++X" or op == "X++": x += 1` `else: x -= 1` | First try, 0 ms. Spells out both plus forms, so it's very clear |
| `in` check | `if "+" in op:` | Shorter: any instruction with a `+` is a plus. No need to list both forms |
| Middle character | `x += 1 if op[1] == "+" else -1` | Every instruction is 3 characters, and the middle one (`op[1]`) is always a sign |
| One-liner | `return sum(1 if "+" in op else -1 for op in operations)` | Turns each instruction into +1 or −1, then `sum()` adds them up |
| Count the signs | `t = "".join(operations)` → `(t.count("+") - t.count("-")) // 2` | Each instruction has **two** signs, so divide by 2. Clever, but harder to explain |

**Best for now:** the `in` check. It's short, clear and hard to get wrong.

```python
# "Conditional expression": a tiny if/else that gives back a value
step = 1 if "+" in op else -1      # read it as: step is 1 if there's a "+", otherwise -1
```

## 🟢 LeetCode 58: Length of Last Word
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | `array = s.split()` → `array[-1]` → `len(...)` | Correct. Lines `array = []` and `strlen = ""` aren't needed: the next lines replace them anyway |
| One-liner | `return len(s.split()[-1])` | Same idea in one line |
| `rstrip` + `split(" ")` | `len(s.rstrip().split(" ")[-1])` | ⚠️ `split(" ")` keeps empty pieces: `"a  b".split(" ")` → `['a', '', 'b']`. That's why you `rstrip()` first |
| Best: WALK FROM THE END | skip the trailing spaces from the right, then count letters until the next space | Never builds a list. It only looks at the end of the string, so it's fast even for a huge string |

```python
# split() vs append: what am I holding?
s.split()                   # ['Hello', 'World']        a list of words
array.append(s.split())     # [['Hello', 'World']]      ❌ ONE item, a list inside a list
array = s.split()           # ['Hello', 'World']        ✅

# Best version: WALK FROM THE END
i = len(s) - 1
while s[i] == " ":          # 1) skip the spaces at the end
    i -= 1
length = 0
while i >= 0 and s[i] != " ":   # 2) count letters until a space (or the start)
    length += 1
    i -= 1
return length
```

## 🏆 LeetCode 4097: Minimum Value of Merged Integers (Weekly Contest 526, Q1)
> My first contest problem, solved solo with no AI and Accepted on the first submit. Q2–Q4 (4098 GCD-Connected Array, 4099 Sort With Locked Indices, 4100 Even XOR Parity path on a tree) are parked until I've learned the tools they need.

| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ | PAIRS loop → `int(str(a) + str(b))` → `append` → `min(values)` | Accepted, 1 ms. Clear and correct. Keeps every merged number in a list |
| BEST SO FAR (no list) | same loop, but keep only `smallest`; replace it when `val < smallest` | Uses no extra list. Same speed here |
| f-string + `zip` one-liner | `min(int(f"{a}{b}") for a, b in zip(nums[::2], nums[1::2]))` | `nums[::2]` = the 1st of each pair, `nums[1::2]` = the 2nd; `zip` pairs them up. Short, but harder to read for now |
| Maths (no strings) | `shift = 10`, then `while shift <= b: shift *= 10` → `a * shift + b` | Moves `a` left by as many digits as `b` has. `b = 0` still works: `a * 10 + 0` |

```python
# Why "glue as text" works: str(23) + str(55) = "2355" → int("2355") = 2355
# ❌ Gluing as numbers just adds: 23 + 55 = 78
# Maths version for a = 23, b = 55: b has 2 digits, so shift = 100 → 23 * 100 + 55 = 2355
# BEST SO FAR version:
smallest = None
for i in range(0, len(nums), 2):
    val = int(str(nums[i]) + str(nums[i + 1]))
    if smallest is None or val < smallest:   # first pair, or a new smallest
        smallest = val
```

## 🟢 LeetCode 9: Palindrome Number
| Version | Code idea | Notes |
|---|---|---|
| Mine #1 ✅ (string) | `string = str(x)` → `string == string[::-1]` | Accepted, 7 ms; `-121` fails by itself because `"121-"` ≠ `"-121"` |
| Mine #2 ✅ (no string, the follow-up) | guard `x < 0` → keep `real = x` → DIGIT PEEL with `rev = rev * 10 + digit` → `real == rev` | Accepted, 21 ms; written first try |
| Two pointers on the string | `l, r = 0, len(s) - 1` → compare `s[l]`, `s[r]`, move inwards | Day 04 palindrome method 2; stops at the first mismatch |
| Half reverse (LeetCode's "best") | guard `x < 0` **or** `x % 10 == 0 and x != 0` → `while x > rev:` build rev → `x == rev or x == rev // 10` | only reverses **half** the digits; never builds a number bigger than x (matters in C++, where ints overflow) |

```python
# The "calculator" trick: rev = rev * 10 + digit, traced for x = 121
# digit 1 → rev = 0 * 10 + 1  = 1   → x = 12
# digit 2 → rev = 1 * 10 + 2  = 12  → x = 1
# digit 1 → rev = 12 * 10 + 1 = 121 → x = 0, stop → 121 == real ✅
# Half reverse stops in the MIDDLE: x = 1221 → (x 122, rev 1) → (x 12, rev 12) → stop, 12 == 12 ✅
```
**Insight:** `x` is chopped to 0 by the loop, so **save a copy first** (`real = x`). And `==` already gives back True/False, so `return string == string[::-1]` is enough.
**Best?** In Python the string one-liner is clearest. The half reverse is the interview answer (half the work, no overflow). *7 ms vs 21 ms is mostly LeetCode timing noise: both look at each digit once, and slicing runs in fast C code.*

---

## 🟢 LeetCode 1342: Number of Steps to Reduce a Number to Zero
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (shortcut + GUARD CLAUSE) | `if num == 0: return 0` · `while num > 1:` halve or subtract · then `steps += 1` for the last 1 → 0 | works for every input 0…1,000,000 (tested); the guard is needed because the shortcut assumes num ≥ 1 |
| Plain loop (simplest) | `while num > 0:` → `num //= 2` if even `else: num -= 1` → `steps += 1` once per round | no special cases: 0 just skips the loop and returns 0 |
| Binary trick (later) | `b = bin(num)[2:]` → `len(b) + b.count("1") - 1` | every halving removes one binary digit, every subtract removes one `1` → no loop at all |

```python
# Plain loop, traced for num = 14
# 14 even → 7 (1) · 7 odd → 6 (2) · 6 even → 3 (3) · 3 odd → 2 (4) · 2 even → 1 (5) · 1 odd → 0 (6)
# Binary trick: bin(14) = '0b1110' → 4 digits + 3 ones - 1 = 6
```
**Insight:** before submitting, test the **smallest allowed input** (here `num = 0`). A shortcut like "+1 at the end" often breaks at the edge.
**Best?** For learning: the plain loop (one rule, no special cases). Fastest: the binary trick (needs binary numbers, a later topic). Mine is correct, just has one more case to remember.

---

## 🟢 LeetCode 1281: Subtract the Product and Sum of Digits of an Integer
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (string loop) | `for number in str(n):` → `prod = prod * int(number)`, `add += int(number)` | ACCUMULATOR × 2; product starts at **1** (starting at 0 would make every product 0) |
| DIGIT PEEL (the "maths" way) | `while n > 0:` → `d = n % 10` · `prod *= d` · `total += d` · `n //= 10` | no text at all; works the same in C++ later |
| USE A BUILT-IN (later) | `digits = list(map(int, str(n)))` → `math.prod(digits) - sum(digits)` | `math.prod` needs `import math` (coming in the modules lesson) |

```python
# DIGIT PEEL, traced for n = 234
# round 1: d = 234 % 10 = 4,  n = 234 // 10 = 23
# round 2: d =  23 % 10 = 3,  n =  23 // 10 = 2
# round 3: d =   2 % 10 = 2,  n =   2 // 10 = 0  → loop stops (n > 0 is False)
```
**Insight:** a string **can** be looped over: `for ch in "234"` gives `'2'`, `'3'`, `'4'`, but each one is **text**, so wrap it in `int()`. Quotes matter: `str(n)` = the variable as text, `"n"` = just the letter n.
**Best?** Both mine and DIGIT PEEL are one pass over the digits (≤ 6 here). Mine is easier to read; DIGIT PEEL skips the text conversion and is the one interviewers expect.

---

## 🔥 HackerRank: Find a String (overlapping matches)
| Version | Code idea | Notes |
|---|---|---|
| Mine ✅ (sliding `find`) | `string.find(sub, i, end)` with `end += 1` each round; count when `!= -1` | works; `find` returns a position or -1 |
| Slice compare (most common) | `if string[i : i + len(sub)] == sub: count += 1` | no method needed, just Day 04 slicing |
| Tidy range | `for i in range(len(string) - len(sub) + 1):` | stops at the last start where a full match fits |
| One line (later) | `sum(1 for i in range(len(string)) if string.startswith(sub, i))` | generator expression: coming in a later lesson |
| ❌ Built-in count | `string.count(sub)` | gives **1** for `"ABCDCDC"`/`"CDC"`: count skips overlaps |

**Insight:** "overlaps included" = check **every** start position yourself (SLIDING WINDOW). Short slices near the end just don't match, so they're harmless.

---

## 🟢 LeetCode 1920: Build Array from Permutation
| Version | Code | Notes |
|---|---|---|
| Mine ✅ | `ans.append(nums[nums[i]])` in a positions loop | first try! |
| Items loop | `for x in nums: ans.append(nums[x])` | `x` is a value **used as a position**: legal here because the values are 0..n-1 |
| List comprehension (later) | `return [nums[x] for x in nums]` | one line |

**Insight:** read nested indexing **inside-out**: `nums[nums[0]]` → `nums[0]` first, then use that as the position.

---

## 🔴 LeetCode 42: Trapping Rain Water (first Hard)
![rain water](lessons/img/rain_water.png)

| Version | Idea | Work done |
|---|---|---|
| Brute force | for every bar, scan the whole list left and right for the tallest | n × n: slow for 20,000 bars |
| Mine ✅ (two BEST SO FAR rows) | `left_max` walking →, `right_max` walking ←, then `min(...) - height[i]` | 3 passes, O(n), plus 2 extra lists |
| Two pointers (the famous one) | `left` and `right` move inwards; always move the side with the **shorter** wall, because that wall decides the water there | 1 pass, no extra lists |

**Insight:** "water above bar i = shorter of the two tallest walls − the bar". Once that sentence is clear, the code is just BEST SO FAR twice. **Precompute once, reuse many times** is the general idea, so we don't re-scan for every bar.

---

## 🟠 LeetCode 1689: Partitioning Into Minimum Number Of Deci-Binary Numbers
| Version | Idea | Notes |
|---|---|---|
| My paper greedy 💡 | list deci-binary numbers per length, subtract the biggest that fits, repeat | right answer, but the list doubles per digit → impossible for 100,000 digits |
| Mine ✅ (BEST SO FAR) | loop the characters, keep the biggest `int(ch)` | 5 lines, one pass, O(n) |
| Early exit | add `if best == 9: return 9` | can't beat 9, so stop early |
| USE A BUILT-IN | `return int(max(n))` | `max` on a string compares characters, and `"0" < "1" < ... < "9"` |

**Insight (FIND THE BOTTLENECK):** each deci-binary number adds at most 1 to every column, so a column holding 8 needs at least 8 numbers, and 8 is always enough (put a 1 in every column that still needs one). Tracing my own greedy column by column is what revealed it.

---

## 🔥 HackerRank: Piling Up! (4th star ⭐⭐⭐⭐)
| Version | Idea | Notes |
|---|---|---|
| Mine ✅ | `pop(0)` / `pop()` the bigger end; `top` starts at `float("inf")`; `ok` FLAG | clear; `pop(0)` shifts the whole list, so it's slow on huge lists |
| Two pointers | `left`, `right` positions move inwards instead of popping | nothing is removed, so every step is instant |
| `collections.deque` | `d.popleft()` / `d.pop()` | a list built for fast removal at BOTH ends (this problem sits in HackerRank's *collections* section) |

**Why the bigger end?** If you leave a big cube for later, it can never sit on top of a smaller one. So the bigger end must go now.
**New ideas:**
- `float("inf")` = "bigger than any number", a good start for a top that only shrinks (the mirror of `best = 0` in BEST SO FAR).
- `print("Yes" if ok else "No")`: a one-line if/else that picks a value.
- `x.pop()` **gives the item back**: `picked = blocks.pop(0)`.

---

## 🟢 LeetCode 412: Fizz Buzz
| Version | Idea | Notes |
|---|---|---|
| Mine ✅ | 4 **exclusive** conditions (`i % 3 == 0 and i % 5 != 0` ...) | order doesn't matter because no two conditions can both be true |
| Classic | check `i % 15 == 0` **first**, then 3, then 5, else `str(i)` | shorter conditions, but **order matters**: 15 would print "Fizz" if 3 came first |
| Build the word | `s = ""`; `if i % 3 == 0: s += "Fizz"`; `if i % 5 == 0: s += "Buzz"`; `result.append(s or str(i))` | no 3-and-5 case at all; easy to extend (7 → "Bazz") |

**Insights:**
- `range` uses commas `range(1, n + 1)`; colons are for slicing `word[1:3]`.
- The return type says `list[str]` → numbers must become text with `str(i)`.
- LeetCode gives `n` as an int already (`n: int`); only HackerRank `input()` needs `int(...)`.

---

## 🟢 LeetCode 1672: Richest Customer Wealth
| Version | Inner part | Notes |
|---|---|---|
| Mine ✅ | `for i in range(len(temp_acc)): balance += temp_acc[i]`, reset `balance = 0` after each customer | correct; reset in the right place |
| Items loop | `for money in account: balance += money` | no positions needed, and no `temp_acc` copy |
| `sum()` ⭐ | `balance = sum(account)` | USE A BUILT-IN: the inner loop becomes one call, and no reset is needed |
| One line | `return max(sum(account) for account in accounts)` | `max` of all the sums (generator expression, coming with comprehensions, Day 09) |

```python
# Best readable version
best = 0
for account in accounts:
    wealth = sum(account)       # fresh total per customer, so no reset line needed
    if wealth > best:
        best = wealth
return best
```
**Insights:**
- Nested data: `for account in accounts` → `account` is a **whole list** (`[1, 2, 3]`), not a number. Ask *"what am I holding?"*
- A value computed fresh each round (`wealth = sum(...)`) can't leak into the next round, so it's safer than a running total you must remember to reset.
- `range()` needs a **number**. `range(list)` → TypeError, so use `range(len(list))`.

---

## 🔥 HackerRank: Merge the Tools!
| Version | Idea | Notes |
|---|---|---|
| My first try ❌ | `pos`/`mul` window + `string.find(ch) == 0` + one shared list | window idea ✅; the check and the storage were wrong |
| Walkthrough version ✅ | `range(0, len(string), k)` + slice + fresh `result = ""` + `if ch not in result` | clear, 7 lines |
| `dict.fromkeys` trick | `print("".join(dict.fromkeys(piece)))` | a dict keeps **first-seen order** and has no duplicate keys, so it removes repeats in order |
| `seen` set (Day 08) | keep a `seen = set()` beside `result`, check `ch not in seen` | faster checks on long pieces |

**Insights:**
- **"Reset per group"**: anything that collects results for ONE group (`result = ""`, `total = 0`) goes **inside** the outer loop.
- `range(0, n, k)` + `s[start : start + k]` = the "cut into chunks" recipe.
- `.find()` searches the **whole** string; `in result` searches only **what I've kept**. Pick the container that matches the question.

---

## 🟠 LeetCode 2161: Partition Array According to Given Pivot
| Version | Idea | Notes |
|---|---|---|
| Mine ✅ | 3 lists (`less`, `equals`, `more`), 3 separate `if`s, `return less + equals + more` | correct; the `+` join is the neat part |
| Tidier | `for num in nums:` + `if / elif / else` | items instead of positions (`i` was only used as `nums[i]`); stops checking after the first match |
| Count the pivots | `equals` → just count them, then `less + [pivot] * count + more` | `[10] * 2` = `[10, 10]` (list repeat, Day 05) |
| List comprehension (Day 09) | `[n for n in nums if n < pivot] + [n for n in nums if n == pivot] + [n for n in nums if n > pivot]` | one line, but walks the list 3 times |

```python
# Tidier version
less, equals, more = [], [], []
for num in nums:
    if num < pivot:
        less.append(num)
    elif num == pivot:
        equals.append(num)
    else:
        more.append(num)
return less + equals + more
```
**Insights:**
- Same shape as 2149: **FILTER into groups, then combine**. 2149 combined by *taking turns*, 2161 by *joining end to end*. Spot the "sort into buckets" pattern.
- ⏱ "Beats 17%" doesn't mean the code is slow: LeetCode timings jump around ±20 ms between runs of the **same** code. All the versions above do the same amount of work (one pass). Judge by **how many times you walk the list**, not by the runtime number.
- Never give a variable the **same name as a parameter** (`pivot = []` erased the number 10).

---

## 🔥 HackerRank: Word Order (first Medium)
| Version | Code for the last part | Notes |
|---|---|---|
| Mine ✅ | `for letter, count in counts.items(): print(count, end=" ")` | works (HackerRank ignores the extra space at the end) |
| `.values()` | `for count in counts.values(): print(count, end=" ")` | only takes what's needed, no unused `letter` |
| join ⭐ | `print(" ".join(map(str, counts.values())))` | one line, no trailing space; `join` needs **strings**, so `map(str, ...)` first |
| unpack with `*` (coming soon) | `print(*counts.values())` | `*` spreads the list into separate `print` arguments, and `print` puts spaces between them |
| `Counter` (Day 13) | `from collections import Counter` · `counts = Counter(words)` | the built-in tally sheet |

**Insights:**
- A dictionary **remembers the order keys were first added**, so "order of first appearance" needs no extra work.
- Name variables after what they hold: the keys are **words**, so `for word, count in ...` (not `letter`). `i` that's never used → `_`.
- `map(int, ...)` turns text into numbers; `map(str, ...)` goes the other way (numbers → text, for `join`).

---

## 🎯 Two Sum (Day 07 bonus / LeetCode 1)
| Version | Idea | Speed | Notes |
|---|---|---|---|
| Mine ✅ (sorted input) | count the numbers `<= target`, then `j` walks back from the biggest, `i` looks for its partner in `range(j)` | two loops inside each other (slow on huge lists) | my own idea! Needs **sorted** input and numbers ≥ 0 |
| Every pair | `for j ...: for i in range(j):` with no counting step | same, two loops | works on **any** order, so it's the simplest correct version |
| TWO POINTERS (sorted) | `left = 0`, `right = len - 1`; sum too big → `right -= 1`, too small → `left += 1` | one pass | same trick as LeetCode 344 |
| `seen` dict ⭐ | for each number: `need = target - number`; if `need in seen` → `[seen[need], i]`, else `seen[number] = i` | **one pass, any order** | the LeetCode-standard answer (LOOKUP TABLE pattern) |

**Insights:**
- `i` and `j` *are* the answer (positions). `nums[i]`, `nums[j]` are only the values.
- `return` inside nested loops exits **both** loops at once, while `break` exits only the inner one.
- `range(j)` for the inner loop means a number is never paired with itself (`[3, 3]` case).
- Edge case found by testing: `0 4 5`, target 4 needs `<=`, not `<`. **Test with 0, duplicates and "no answer".**
- ⚠️ LeetCode's input is **not sorted**, and sorting it would change the positions. To submit there, use "every pair" or the `seen` dict.

---

## 🔁 Palindrome (Day 04)
### A. Compare with reverse ✅ (USE A BUILT-IN)
```python
word = word.lower()
is_palindrome = word == word[::-1]
```
One line, very readable. It builds a whole reversed copy, which is fine.

### B. TWO POINTERS ✅ (my idea, fixed)
```python
n = -1
count = 0
for i in range(len(inp)):
    if inp[i] != inp[n]:
        count += 1
    n -= 1
```
**Why it's a real technique:** this is how it's done in languages without `[::-1]`, and it's the basis of many interview problems.
**Improvements I could make:**
- Only check **half** the word, `range(len(inp) // 2)`, because the second half repeats the same comparisons in reverse.
- **EARLY EXIT:** `break` at the first mismatch. One mismatch already means "not a palindrome".
- Use `inp[-1 - i]` instead of a separate `n` variable.

---

## 🔤 Vowel counter (Day 04)
### A. ACCUMULATOR + `in` ✅
```python
total = 0
for ch in sentence.lower():
    if ch in "aeiou":
        total += 1
```
### B. `.count()` for each vowel ✅
```python
s = sentence.lower()
total = s.count("a") + s.count("e") + s.count("i") + s.count("o") + s.count("u")
```
Works, but goes through the sentence 5 times and repeats itself. **A is better.**

**Insight:** `ch in "aeiou"` replaces 5 `or` checks. **Membership checks (`in`)** are one of Python's superpowers.

---

## 🖨 Print Function (HackerRank)
| Approach | Code idea | Verdict |
|---|---|---|
| `end=""` | `print(i, end="")` in a loop | ✅ Simplest. No variable needed |
| String ACCUMULATOR (mine) | `result += str(i)` then print | ✅ Useful when you need the text later |
| Maths | `number = number * 10 + i` | ❌ Breaks at 10 (two digits) |
| `join` (coming soon) | `"".join(str(i) for i in range(1, n + 1))` | ✅ One line. The "Pythonic" way |

**Insight:** testing the maths idea against **n ≥ 10** caught the bug. Always test the boundary where things change (one digit → two digits).

---

## ➕ Sum of 1 to 100 (Day 03 bonus)
| Approach | Code | Work done |
|---|---|---|
| ACCUMULATOR loop | `total += i` for i in 1–100 | 100 additions |
| Built-in | `sum(range(1, 101))` | Same work, one line |
| **Maths formula** 🤯 | `n * (n + 1) // 2` | **1 calculation**, for any n! |

**The story:** young Carl Friedrich Gauss supposedly worked this out at school. Pair 1 with 100, 2 with 99, 3 with 98... and each pair makes 101. There are 50 pairs, so 50 × 101 = **5050**.
**Insight:** sometimes the best "algorithm" is **thinking** instead of looping. With n = 1 billion, the loop takes ages but the formula is instant.

---

## 🔢 Even filter (Day 03 and Day 05)
| Approach | Code | When |
|---|---|---|
| `range` with step | `range(2, 21, 2)` | ✅ When you're **generating** evens yourself |
| FILTER with `%` | `if num % 2 == 0: even.append(num)` | ✅ When the numbers **come from somewhere else** (a list or input) |
| List comprehension (coming soon) | `[n for n in numbers if n % 2 == 0]` | ✅ The one-line Pythonic FILTER |

**Insight:** if you control the data, **generate only what you need** rather than generating everything and filtering.

---

## 🌗 Python If-Else (HackerRank)
**Nested** `if` inside `else` → **FLATTEN WITH ELIF**. Use the problem's own numbers (`2 <= n <= 5`) so the code reads like the problem statement.
**Insight:** `elif` only runs when everything above it was False, so later checks can **assume** the earlier ones failed (e.g. "it's even" after handling odd).

---

## 🔁 Loops (HackerRank)
`range(0, n + 1)` gives n+1 items, but `range(n)` gives exactly n.
**Insight:** for "do something n times", **`range(n)` is the default**. Only change the start or stop when the problem says so.

## LeetCode 2405. Optimal Partition of String (Medium) · 2026-11-27
**Idea (the box game):** fill boxes left to right; when the next letter is already in the current box, close it and open a new one. Count boxes.
- `count` starts at **1** (one box is open before any letter).
- The letter that causes the cut goes **into the new box**, so `.add(letter)` runs every time (write it once, after the `if`).
- **Pattern:** GREEDY (cut only when forced → fewest pieces) + "seen before?" SET.

## HackerRank: Check Strict Superset (Easy) · 2026-11-27 · 🏅 Python gold
- `A > B` = A has everything in B **and** at least one extra. `>=` allows equal.
- **ALL-MUST-PASS FLAG:** start `True`, only look for a failure, print once after the loop. (Starting `False` and flipping to `True` = "any passes" ≠ "all pass".)
- `not A > B` reads as `not (A > B)`: the comparison runs first.
- Shorter: `all(A > set(input().split()) for _ in range(n))`

## LeetCode 383. Ransom Note (Easy) · 2026-11-28
- Count the magazine (dictionary COUNTING), then walk the **note** and **use one up** (`-= 1`).
- Fail when the letter is missing **or** its count is 0: `if k not in d or d[k] == 0` (`not in` first, so `or` skips `d[k]` and there's no KeyError).
- Way 2: `del d[k]` when the count hits 0 → then only `not in` is needed.
- One key's value = `d[key]`. `.values()` = all values, takes no argument.

## LeetCode 242. Valid Anagram (Easy) · 2026-11-29
- **Own idea:** count both strings into two dictionaries, then `return dicts == dictt` (same keys + same counts, order doesn't matter).
- Other ways: `sorted(s) == sorted(t)`; or one dict, +1 for s and -1 for t, then all counts must be 0.
- **Pattern:** DICTIONARY COUNTING ×2 + COMPARE.

## LeetCode 49. Group Anagrams (Medium) · 2026-11-30
- **Key = the word's letters sorted** (`"".join(sorted(w))`): anagrams share the same key.
- **Value = a list of the words** with that key. New key → `d[key] = [word]`; seen key → `d[key].append(word)`.
- Answer = `list(d.values())`.
- **Pattern:** DICTIONARY OF LISTS (GROUPING). Same if/else shape as counting; `= 1`/`+= 1` becomes `= [w]`/`.append(w)`.
- Keys must be unchangeable (str, number, tuple). A list as a key → `TypeError: unhashable type: 'list'`.

## LeetCode 387. First Unique Character (Easy) · 2026-12-01
- Count every letter, then walk the string **again in order** and return the first position whose count is 1; `return -1` after the loop.
- Position: own manual `count += 1`, or `range(len(s))`, or `enumerate(s)` (gives position and letter together).

## LeetCode 347. Top K Frequent Elements (Medium) · 2026-12-02
- **Own way:** COUNT with a dictionary, then repeat k times: BEST SO FAR over the dictionary (best count + best key), append the key, `del` it, reset the best. About k × (different numbers) steps.
- **Shortcut:** `sorted(counts, key=counts.get, reverse=True)[:k]`. `sorted()` on a dict gives the **keys** as a list; `key=counts.get` says what to sort by (the value); `reverse=True` = biggest first. Time: n log n.
- **Better (the follow-up wants faster than n log n): BUCKETS.** Make a list where the **position = a count** and the item = the numbers with that count. Walk from the biggest position down until you have k numbers. About n steps. (Idea only: try it yourself later.)
- **Library:** `collections.Counter(nums).most_common(k)` does the counting and the top k in one call (later, with libraries).
- **Pattern:** DICTIONARY COUNTING + BEST SO FAR repeated k times.

## LeetCode 442. Find All Duplicates in an Array (Medium) · 2026-12-03
- **Own way (first try):** a set of numbers seen **exactly once so far**. Already in the set → second time → append to the answer and remove it. Not in the set → add it. Time O(n).
- **Space:** this is NOT constant. The set can grow with the input. LeetCode accepts it anyway because it only checks the answer, not the memory rule.
- **Other way:** dictionary COUNTING, then keep the keys whose count is 2 (O(n) time, O(n) space).
- **Meets constant space: SIGN-FLIP.** Every number is 1..n, so the number `x` points to position `x - 1` in the same list. Flip the value there to negative to mean "x seen"; if it is already negative, `x` is a duplicate. The input list is the notebook. (Idea only: try it yourself later.)
- **Lesson:** "O(n) time" and "constant space" are two separate conditions; a container that grows with the input breaks the second one.
- **Pattern:** "SEEN BEFORE?" SET (toggle version).

### 🧭 How to FIND the sign-flip idea (nobody invents it from nothing: you reach it in 3 small steps)
1. **Solve it the simple way first:** a set of "seen" numbers. Correct, but O(n) space.
2. **Ask "can I drop the extra memory?" and read the constraints for clues.** The numbers are exactly 1..n, so each number can have its own spot: a plain list of tick boxes (`seen[number]`) replaces the set. Still extra memory, but now it is a list **indexed by the number**.
3. **Ask "is there free space I'm already holding?"** `nums` has n spots and we need n tick boxes. All values are positive, so the **sign is unused**: the sign becomes the tick box, and the second list disappears.

**Clues that say "mark inside the input":** the values are 1..n (same size as the list) · the problem asks for **constant extra space** (no set / dict / second list allowed, so the only memory left is the input itself) · the values are positive, so the sign is free.

**Misreads to avoid (all happened on 3 Dec):**
- `nums[x - 1]` is **the item at position `x - 1`**, not "the previous element". The `- 1` only fixes "numbers start at 1, positions start at 0".
- `-nums[x - 1]` is the **sign flipped** on that item. The `- 1` is inside the brackets and is already used up when the position is worked out.
- `for number in nums` gives **values**, not positions, and it reads each item as it is *now*, so an item can already be negative (hence `abs`).
- The tick goes on the spot that belongs to the number we just read, not on the item we are reading.

**Related problems (same trick):** 448 Find All Numbers Disappeared in an Array · 645 Set Mismatch · 268 Missing Number · 287 Find the Duplicate Number · 41 First Missing Positive. Schedule: progress.md → "Use the input as storage".

## LeetCode 4130. Time Needed to Receive Candy (Medium, Biweekly 197 Q1, solo AC) · 2026-12-05
- Round-by-round simulation: each bag, work out how many of the base 4/8 each queue actually uses (capped by how many people are left), spill the unused share to the other queue, subtract, advance the clock by 5 if children still remain.
- Bob = the last child, so `numChildren += 1` tracks "children left including Bob"; the moment that hits 0, Bob was just served.
- **Why it's still correct even though adult-side spillover (children deficit → extra candies to adults) was never coded:** any round where the children's queue has a deficit is, by definition, the round that empties it completely — which means Bob (always last) is served in that exact round. So no later round ever depends on how the leftover candies were credited to adults; the gap is invisible to this specific question.
- **Pattern:** ROUND SIMULATION + SPILLOVER (one-directional check is enough here because the "short" side is always the terminating side for the thing you're asked about).

## LeetCode 4132. Valid Prefix Sum Rearrangement (Biweekly 197 Q2, attempted, not AC) · 2026-12-05
- Attempt checked `if sum(nums) < k: return nums` and ran a pair-sum (`i + j == k`) double loop — both are the wrong question. The real question is about **prefix sums** (running totals as you place elements one by one), not pair sums.
- **Verified insight to keep:** the *last* prefix sum, no matter the order, is always `sum(nums)` (the whole array placed). So if `sum(nums) == k`, **no rearrangement can ever work** — that's an instant `return []`, not `< k`.
- Full correct solution not written up yet — need the complete problem text (examples 2–3, constraints: are negatives allowed? array length bound?) before committing to an approach. Revisit with the full statement.
- **Pattern to watch for:** PREFIX SUM vs PAIR SUM — don't reach for a two-loop pair check just because a problem mentions a target `k`; check what's actually being summed (a running prefix, not two elements).

## LeetCode 136. Single Number (Easy) · 2026-12-06
- **Own way:** dictionary COUNTING, then scan for the key whose count is 1 (fixed `.values()` → `.items()`: `.values()` only hands over the counts, with nothing to pair them with a key, so unpacking into `key, value` had no second part to unpack). O(n) time, O(n) space.
- **Classic alternate — XOR CANCEL:** `result = 0; for n in nums: result ^= n; return result`. Every paired number XORs with itself and cancels to 0 (`a ^ a = 0`), and XOR doesn't care about order, so only the unpaired number survives. O(n) time, **O(1) space** — meets the follow-up constraint the dict version doesn't.
- **Pattern:** DICTIONARY COUNTING + XOR CANCEL.

## LeetCode 238. Product of Array Except Self (Medium, Blind 75) · 2026-12-07
- **First attempt (recursion):** tried a recursive helper, but called it as a free function (`recursion(nums)`) instead of `self.recursion(nums)` → `NameError`. Deeper issue: recursion doesn't fit here — this problem isn't "shrink to a smaller version of the same question," it's "combine a left-side running value with a right-side running value," which is naturally an iterative two-pass shape, not a recursive one.
- **Second attempt (nested loop, brute force):** for each `i`, loop over the rest of the array and multiply — correct idea, but O(n²), and the problem requires O(n) and forbids division (so the one-line `total = math.prod(nums)` then divide-out trick is explicitly blocked).
- **Accepted solution — PREFIX/SUFFIX PASS:**
  ```python
  class Solution:
      def productExceptSelf(self, nums: list[int]) -> list[int]:
          n = len(nums)
          answer = [1] * n

          prefix = 1
          for i in range(n):
              answer[i] = prefix
              prefix = prefix * nums[i]

          suffix = 1
          for i in range(n - 1, -1, -1):
              answer[i] = answer[i] * suffix
              suffix = suffix * nums[i]

          return answer
  ```
  Pass 1 (left to right) fills `answer[i]` with the product of everything *before* `i`. Pass 2 (right to left) multiplies in the product of everything *after* `i`. Left-product × right-product = everything except `nums[i]`, with no division and O(1) extra space (the running `prefix`/`suffix` variables, not full extra arrays).
- **Pattern:** PREFIX/SUFFIX PASS (added to the pattern library) — two single linear passes, one from each direction, combined at each position; generalizes beyond multiplication (works for sums, max, etc. wherever there's no clean "undo" operation like division).

## LeetCode 485. Max Consecutive Ones (Easy) · 2026-12-08
- **Own way (accepted, first try, 0 ms):** `count` is the run length right now, `countmax` is the longest run so far. A `1` adds 1 to `count`; a `0` resets `count` to 0. After the if/else, `if countmax < count: countmax = count`. The best-so-far check sits inside the loop, after the if/else, so a run of 1s at the very end still counts.
- **Shorter:** `countmax = max(countmax, count)` replaces the 2-line `if`.
- **Alternate (string trick):** join the numbers into text and split on `"0"`; the longest piece is the answer. Clear to read, but builds extra strings.
- **Pattern:** STREAK COUNTER (ACCUMULATOR with a reset + BEST SO FAR).

## LeetCode 724. Find Pivot Index (Easy) · 2026-12-08 (not AC, retry 2026-12-09)
- **First try (wrong):** one loop with `prefix += nums[i]` and `suffix += nums[x - 1 - i]`, compare, `return i + 1`. On `[1,7,3,6,5,6]` it returned 6 instead of 3. The two sums walk toward each other and overlap (at step `i`, `suffix` is the last `i+1` numbers, not everything right of `i`), `prefix` already counted the pivot, and `+ 1` isn't needed since the answer is an index.
- **Fix to try:** `total = sum(nums)`, `left = 0`, then for each `i`: `right = total - left - nums[i]`; if `left == right` return `i`; add `nums[i]` to `left` AFTER the check; return `-1` at the end.
- **Compare with 238:** 238 needed an answer at every index, so it built prefix and suffix in two passes. 724 needs one yes/no per index, so the total replaces the whole suffix pass.

## LeetCode 1768. Merge Strings Alternately (Easy) · 2026-12-09
- **Accepted (own code, two fixes after hints):** `count` = the longer length, loop `range(count)`. `if i < x1 and i < x2` adds one letter from each; once the shorter string runs out, `elif x1 > x2` adds `word1[i]` or `elif x2 > x1` adds `word2[i]`. Safe because `i` is always below the longer length, and only the longer string can still have a letter when the first `if` fails.
- **First attempt (wrong):** looped `range(x1)` only, so a longer `word2` was never reached. `elif` lines checked `i == x1 - 1`, but at that index the first `if` is still True, so they never ran.
- **Second attempt (wrong):** looped to the longer length but added `word1[count:]` / `word2[count:]` with `break`. `count` is the longer length, so the slice started past the end and gave `""`. The leftover starts at the SHORTER length.
- **Alternate A (shorter + slice):** loop to `min(x1, x2)` adding both letters, then after the loop `finalstring += word1[shorter:] + word2[shorter:]`. One of the two slices is always `""`, so no `if` is needed.
- **Alternate B (two independent ifs):** loop to the longer length with `if i < x1:` add `word1[i]`, then a separate `if i < x2:` add `word2[i]` (not `elif`, since both can be True).
- **Pattern:** LOOP TO THE LONGER, GUARD EACH SIDE (new). Also: slicing past the end is safe (`"ab"[5:]` is `""`), indexing past the end is an IndexError.

## LeetCode 1512. Number of Good Pairs (Easy) · 2026-12-10
- **Own way (accepted on Run, first try, 0 ms):** two full loops over every position, `if nums[i] == nums[j] and i < j: count += 1`. The `i < j` test is what stops a pair being counted twice (as `(0, 3)` and `(3, 0)`) and stops a position matching itself. 36 combinations checked for 6 numbers.
- **Tighter:** start the inner loop at `i + 1` (`for j in range(i + 1, len(nums))`) and drop `i < j`: only the 15 useful combinations are visited.
- **O(n) alternate (dictionary COUNTING):** count how many times each value appears; a value seen `c` times makes `c * (c - 1) // 2` pairs. Or walk once, and for each number add how many times it was already seen before adding it to the dictionary.
- **Pattern:** ALL PAIRS (i < j).

## LeetCode 1450. Number of Students Doing Homework at a Given Time (Easy) · 2026-12-11
- **First attempt (wrong, passed both Run examples by luck):** `for time in endTime: if queryTime <= time: student += 1`. It only asked "has the student not finished yet?" and never asked "has the student started?". Counter-example: `startTime = [1, 5]`, `endTime = [10, 10]`, `queryTime = 3` gives 2, answer is 1. Also `for time in endTime` hands over values with no position, so `startTime[i]` couldn't be read.
- **Fixed (own code):** `for i in range(len(endTime)): if queryTime <= endTime[i] and queryTime >= startTime[i]: student += 1`. Both halves of the rule, joined with `and`, for the same student `i`.
- **Shorter alternates:** chained comparison `startTime[i] <= queryTime <= endTime[i]`; or `for s, e in zip(startTime, endTime): if s <= queryTime <= e: count += 1`; or `sum(s <= queryTime <= e for s, e in zip(startTime, endTime))`.
- **Pattern:** PARALLEL LISTS, SAME INDEX (new). Lesson: passing the examples is not proof; invent a small counter-example where each half of the rule matters.

## LeetCode 1732. Find the Highest Altitude (Easy) · 2026-12-12
- **Own way (Accepted, 80/80 testcases, 0 ms, 100% runtime):** `current` is the running altitude (`current += altitude` for each gain), `best` is the highest so far, starting at 0 so the starting point counts. `if current > best: best = current`.
- **Pattern:** BEST SO FAR over a running total (same as 1672 and 485, with a running sum instead of a count).

## LeetCode 2119. A Number After a Double Reversal (Easy) · 2026-12-13
- **Own way (Accepted, 129/129, 0 ms, 100% runtime):** reverse the text with `[::-1]`, turn it into an int (this drops leading zeros), turn it back into text, reverse again, convert to int, compare with `num`.
- **Shortest alternate (one line):** `return num == 0 or num % 10 != 0`. Only numbers ending in 0 (other than 0 itself) lose a digit in the double reversal.
- **Pattern:** no named pattern; the trick is to notice what the reversal drops (trailing zeros).

## LeetCode 1550. Three Consecutive Odds (Easy) · 2026-12-14
- **Own way (Accepted):** loop `i` over every position that still has two numbers after it (`range(len(arr) - 2)`), and check `arr[i]`, `arr[i + 1]`, `arr[i + 2]` are all odd with `and`. Returns `True` on the first match.
- **Streak alternate (the STEP plan):** `streak += 1` for each odd, `streak = 0` for each even, return `True` when `streak == 3`. Same answer, and it reads like the 485 counter.
- **Short arrays:** `range` is empty when `len(arr) < 3`, so the loop never runs and the answer is `False`, with no index error.
- **Pattern:** FIXED-WIDTH WINDOW (look at 3 neighbours at a time, stop the loop early enough that `i + 2` stays in range).

## LeetCode 283. Move Zeroes (Easy) · 2026-12-24
- **Own way (Accepted 75/75, 716 ms, beats 6.41%):** for each `0`, `nums.append(nums[i])` then `nums.remove(nums[i])`. The zero travels to the back and the rest slides left, so the order survives. It is genuinely correct — when the loop reaches `i`, every earlier zero is already at the back, so "the first `0` in the list" is the one at `i` (brute-tested on 3000 random lists).
- **Why only 6.41%:** `.remove()` searches the list *and* shifts every item after it one step left. Each zero costs O(n), so the whole thing is O(n²). That is the 716 ms.
- **Alternate (easy to read):** `kept = [x for x in nums if x != 0]`, then `nums[:] = kept + [0] * (len(nums) - len(kept))`. O(n) time, O(n) extra space. **`nums[:] = ...` is the in-place part — plain `nums = ...` would only rebind the name and the judge would see no change.**
- **Optimal (the interview answer):** **WRITE POINTER**. Walk once; every non-zero gets written at `nums[write]` and `write += 1`; after the walk fill `write..end` with zeros. O(n) time, O(1) space.
- **One-pass variant:** swap instead of overwrite — `nums[write], nums[read] = nums[read], nums[write]` — the zero sitting at `write` gets thrown back to `read`, so no second fill loop is needed.
- **Pattern:** WRITE POINTER (same family as TWO POINTERS, but both move forward: one reads, one writes). Reuse it for 26 Remove Duplicates, 27 Remove Element, 844 Backspace String Compare.

## LeetCode Weekly Contest 534, Q1. Maximum Reachable Level (Easy) · 2026-12-27
- **Own way (Accepted, solo in the contest): SIMULATION.** A running `time`, and before each level the question "would paying for this one still fit in `t`?" (`if time + fastRate <= t`). If not, `break` — safe, because the price only ever rises (fast → slow), so a level you cannot afford now you can never afford later. The cap is the `while x < 100`.
- **Tidy-up 1:** inside `while x < 100`, if `x < 70` is False then `x >= 70` is already True — `elif x >= 70:` can be plain `else:`.
- **Tidy-up 2:** count the minutes DOWN (`t -= rate`) instead of a `time` that grows. Then pick `rate = fastRate if x < 70 else slowRate` first, and the buy/stop code is written once instead of twice.
- **Optimal (O(1), the interview answer): BUY IN BULK.** Nothing changes inside a price band, so divide instead of looping. Cheap band: `min(70 - x, t // fastRate)` levels at `fastRate`; then the slow band: `min(100 - x, t // slowRate)`. **`t // rate` = "how many can I afford", `min(want, can)` = "how many I actually take".**
- **Also worth knowing: cost() + BINARY SEARCH ON THE ANSWER.** `cost(level)` = `fast_levels * fastRate + slow_levels * slowRate`, which only grows as `level` grows → binary search the biggest level with `cost(level) <= t`. Use `mid = (lo + hi + 1) // 2` when hunting the LAST true, or the loop hangs. This shape (easy check + monotonic answer) runs through a lot of Mediums/Hards.
- **Pattern:** BANDED COUNTING / BUY IN BULK (new) — when a cost changes at a threshold, split the range at the threshold and use division in each piece instead of a loop. Sister pattern: BINARY SEARCH ON THE ANSWER (new).
