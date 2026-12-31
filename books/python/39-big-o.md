# How fast is fast? Big-O
> Don't ask how long it takes. Ask how much longer it takes when there is ten times as much.

::: story Two ways to find Bilal
On platform 1 stand 100 people. Meera is looking for Bilal.

**Way A:** she goes from one to the next: "Are you Bilal?" With bad luck 100 questions.

**Way B:** the people stand sorted by name. She asks the one in the middle: "Before or after B?" Half of them drop out. After 7 questions she has him.

Now a festival train arrives: **1,000,000 people.** Way A: a million questions, 12 days at one per second. Way B: **20 questions.**
:::

With 100 people, both ways are fine. The difference only shows when things grow. **Big-O** describes exactly this growth, and it's the language of all the chapters from here on.

## Counting steps

```python
def way_a(n):                 # worst case: one after the other
    return n

def way_b(n):                 # halve until only one is left
    steps = 0
    while n > 0:
        n //= 2; steps += 1
    return steps

for n in (100, 10_000, 1_000_000, 1_000_000_000):
    print(f"{n:>13,} people   A {way_a(n):>13,}   B {way_b(n)}")
```
```out
          100 people   A           100   B 7
       10,000 people   A        10,000   B 14
    1,000,000 people   A     1,000,000   B 20
1,000,000,000 people   A 1,000,000,000   B 30
```

From a million to a billion: way A needs a thousand times longer, way B only **ten questions more**.

## The spelling

`O(...)` means: "grows about like …". Two rules make it simple:

1. **Only the fastest-growing part counts.** `n² + 5n + 200` → **O(n²)**. With n = 1,000 the n² is a million, all the rest 5,200.
2. **Fixed factors drop out.** `3n` → **O(n)**. A faster computer changes the 3, but not the shape of the curve.

| Name | Say | Example | n = 1,000 | n = 1,000,000 |
|---|---|---|---|---|
| **O(1)** | constant | look into a dict | 1 | 1 |
| **O(log n)** | logarithmic | halving in sorted things | 10 | 20 |
| **O(n)** | linear | go through once | 1,000 | 1,000,000 |
| **O(n log n)** | n log n | sorting | 10,000 | 20,000,000 |
| **O(n²)** | quadratic | everybody with everybody | 1,000,000 | 10¹² |
| **O(2ⁿ)** | exponential | all subsets | 10³⁰¹ | forget it |
| **O(n!)** | factorial | all orders | forget it | forget it |

```svg
<svg viewBox="0 0 640 300" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<path d="M50 20V260H610" stroke="currentColor" stroke-width="2" fill="none" opacity=".6"/>
<g fill="none" stroke-width="3.5" stroke-linecap="round">
<path d="M50 256H600" stroke="#76b900"/><path d="M50 258C90 246 200 240 600 234" stroke="#2fb5a8"/><path d="M50 260L600 160" stroke="#4aa3ff"/>
<path d="M50 260C250 215 430 140 600 40" stroke="#f0a020"/><path d="M50 260C150 250 260 180 330 25" stroke="#ff6b6b"/><path d="M50 260C100 258 135 200 150 25" stroke="#c678dd"/></g>
<g fill="currentColor"><text x="560" y="277">more n →</text><text x="160" y="36">O(2ⁿ)</text><text x="340" y="40">O(n²)</text><text x="505" y="66">O(n log n)</text><text x="540" y="156">O(n)</text><text x="535" y="226">O(log n)</text><text x="555" y="252" font-size="12">O(1)</text><text x="14" y="16">steps</text></g>
</svg>
```

## Reading code: the four rules

**Rule 1: one loop over n things is O(n).** Two loops *one after the other* are still O(n): n + n = 2n.

**Rule 2: a loop inside a loop multiplies.**

```python
def pairs(a):
    steps = 0
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            steps += 1
    return steps

for n in (10, 100, 1000): print(n, pairs(range(n)), n * (n - 1) // 2)
```
```out
10 45 45
100 4950 4950
1000 499500 499500
```

Ten times as many items, a hundred times as many steps: that's the fingerprint of O(n²). That it's only half of n² doesn't matter.

**Rule 3: whoever halves is O(log n).** Every time the rest shrinks by a *factor*, not by a fixed number.

**Rule 4: look into the hidden loops.** One short line may contain a long one:

| Line | Hidden cost |
|---|---|
| `x in my_list` | O(n) |
| `x in my_set`, `d[key]` | O(1) on average |
| `my_list.insert(0, x)`, `my_list.pop(0)` | O(n) |
| `my_list.append(x)`, `my_list.pop()` | O(1) |
| `my_list[a:b]` | O(b − a), it copies |
| `sorted(a)`, `a.sort()` | O(n log n) |
| `min(a)`, `sum(a)`, `max(a)` | O(n) |
| `s += "x"` in a loop | O(n) each time in theory |
| `"".join(parts)` | O(total length), once |

::: warn The most frequent trap of all
```py
for x in a:                 # n times
    if x in b: ...          # b is a list: n steps each
```
Looks like one loop, and is **O(n²)**. One line in front, `b = set(b)`, makes it O(n). In chapter 33 that was the difference between 314 µs and 0.012 µs per question.
:::

## How much can a computer do?

As a rule of thumb: Python manages about **10 million simple steps per second**, C++ around a hundred times more. From this you can read off, before you write anything, which idea is good enough:

| n up to | Good enough in about a second | Think of |
|---|---|---|
| 10 | O(n!) | try all orders |
| 20 | O(2ⁿ) | all subsets, backtracking |
| 200 | O(n³) | three loops, small DP tables |
| 3,000 | O(n²) | two loops |
| 200,000 | O(n log n) | sorting, heap, binary search |
| 5,000,000 | O(n) | one pass, dict, two pointers |
| 10¹⁸ | O(log n) | halving, formulas |

::: key The secret of the problem text
In contest problems and interviews the limits are written there: "1 ≤ n ≤ 10⁵". This isn't decoration, **it's a hint**. 10⁵ squared is 10¹⁰: too slow. So you're looking for O(n log n) or O(n). You know what to look for before you have an idea.
:::

## Space: the other currency

Memory is counted in the same way. *Extra* memory, without the input.

```python
def two_sum_slow(a, goal):          # O(n²) time, O(1) space
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] + a[j] == goal: return i, j

def two_sum_fast(a, goal):          # O(n) time, O(n) space
    seen = {}
    for i, x in enumerate(a):
        if goal - x in seen: return seen[goal - x], i
        seen[x] = i

print(two_sum_slow([12, 7, 30, 15], 45), two_sum_fast([12, 7, 30, 15], 45))
```
```out
(2, 3) (2, 3)
```

Meera pays with a notebook (memory) and saves walking (time). This **trade** is the most frequent trick in the second half of this book. A function that calls itself also needs space: one sheet of paper for each call still open (chapter 49).

## Best, average, worst

Looking for Bilal in a row: with luck he stands right at the front (best: O(1)), on average in the middle (n/2, so O(n)), with bad luck at the back (worst: O(n)). If nobody says anything, **worst case** is meant. Two well-known exceptions: dict lookups are said to be O(1) and quicksort O(n log n), although their very rare worst cases are O(n) and O(n²).

There's one more word: **amortised**. `append` is usually very quick, but now and then the list has to move into a bigger house. Spread over many appends it's still O(1) each. In the next chapter we'll measure that.

::: fun Why the slow one sometimes wins
For n = 10, two simple loops often beat the clever method, because the clever one has more to prepare. Python's own `sorted` uses this: short pieces are sorted by the "slow" insertion sort. Big-O is about *large* n.
:::

::: job In the interview
You'll be asked after **every** problem: "What's the complexity?" Always say both, with a reason: *"Time O(n), because I look at each item once and the dict lookup is constant. Space O(n), because in the worst case the dict holds all items."* And say it **before** writing code: "The simple way would be O(n²). With a dict I can get to O(n), shall I write that?" This one sentence separates practised people from beginners.
:::

::: try Guess, then measure
Write down your guess: how much longer does `sorted` take with 1,000,000 numbers than with 100,000? And `pairs` from above with 2,000 instead of 1,000? Then measure it with `time.perf_counter()`.
:::

::: can I can …
- [ ] explain O(n) and O(log n) with the people on the platform
- [ ] simplify `3n² + 100n + 7`
- [ ] find the hidden loop in `if x in my_list`
- [ ] tell from n ≤ 100,000 which ideas are too slow
- [ ] say time and space for a piece of code, each with a reason
:::

::: quiz
Q: Two loops one after the other, each over n. O of what?
A: O(n). n + n = 2n, and fixed factors drop out.
Q: `while n > 1: n = n // 3`. O of what?
A: O(log n). Whether you halve or divide by three only changes a fixed factor.
Q: A program needs 2 seconds for 1,000 items and 200 seconds for 10,000. What does that smell like?
A: O(n²): ten times as much input, a hundred times as long.
Q: Why isn't O(1) always faster than O(n)?
A: O(1) only says that it doesn't grow. If the constant is an hour, a loop over ten items wins.
Q: The limit is n ≤ 20. What does this tell you?
A: 2²⁰ is about a million, so trying all subsets is allowed, and probably wanted.
:::
