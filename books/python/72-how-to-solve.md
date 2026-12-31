# How do you crack a problem you've never seen?
> No magic. Six steps, one table with hints, and the courage to begin with a bad solution.

::: story The locked box
In the lost property office stands a box without a label. It has a lock with four wheels. Bittu turns them wildly. Asha looks at it for a while. Then she asks: "Whose is it? What do we know? Is there an easier lock like this?"

"You aren't doing anything," complains Bittu.

"I am," says Asha. "I'm finding out **what kind of box** it is."

Two minutes later it's open. On the bottom someone had stuck a note with a birthday.
:::

By now you know about forty tools. The hard part is no longer *using* them. It's **choosing the right one**. This chapter is about that moment, when you've read a problem and your head is empty.

## Six steps

```flow
1 Understand | say it in your own words
2 Example | by hand, on paper
3 Simple | the slow solution that's surely right
4 Waste | what's calculated twice?
5 Write | only now
6 Test | the example, the edge, the big one
```

**1. Understand.** What goes in? What comes out? May numbers be negative, equal, zero? Is it sorted? How large is n?

**2. An example by hand.** Not the one from the problem; one of your own, with 5 to 7 elements. *Watch your own head* while you solve it. What did you do? Often that's already the algorithm.

**3. The simple solution.** Always say it. "I could try all pairs, that would be n²." That's not shameful. It's a safe place to start from.

**4. Look for the waste.** This is the heart of it. Where does the slow solution do the same work again and again?

| Waste | Medicine |
|---|---|
| searching for the same thing again and again | dict or set |
| adding up the same pieces again | running totals |
| looking for the smallest again and again | heap, sorted order |
| starting all over again for every beginning | sliding window, two pointers |
| the same smaller question again | write it down: dynamic programming |
| trying possibilities that can no longer win | sort, cut off early, binary search |
| comparing with everyone, although only the nearest larger one counts | monotonic stack |

**5. Write.** With good names. Small functions.

**6. Test.** Follow your example line by line. Then the edge cases. Then: is the largest input fast enough?

## The size tells you the solution

Before you think of anything, look at n (chapter 39):

| n up to | You may use | Smells like |
|---|---|---|
| 10 | n! | all orders |
| 20 | 2ⁿ | all subsets, bitmask |
| 40 | 2ⁿᐟ² | split into two halves |
| 400 | n³ | interval DP, Floyd-Warshall |
| 5,000 | n² | table with two sides |
| 200,000 | n log n | sort, heap, binary search, segment tree |
| 10⁷ | n | one pass |
| 10¹⁸ | log n | binary search, digits, matrix powers |

## The word tells you the tool

| The problem says … | Think of | Chapter |
|---|---|---|
| "sorted" | binary search, two pointers | 51, 43 |
| "longest / shortest **connected** piece" | sliding window | 44 |
| "how many pieces with the sum k" | running totals + dict | 45, 42 |
| "the next larger one" | monotonic stack | 46 |
| "the k largest", "the k nearest" | heap | 54 |
| "smallest x **so that** it's enough" | binary search over the answer | 51 |
| "all possibilities", "print all …" | backtracking | 56 |
| "how many ways", "cheapest way", choices one after the other | dynamic programming | 65–67 |
| "fewest steps", all steps cost the same | BFS | 61 |
| "cheapest way", different costs | Dijkstra | 63 |
| "must come before" | topological sorting | 62 |
| "do they belong together?" | union-find | 62 |
| "from … to …", appointments | sort by start or end | 58 |
| "begins with" | trie | 55 |
| "each occurs twice, one doesn't" | xor | 59 |
| "brackets", "nested" | stack | 46 |
| "n people, m jobs" | matching | 70 |

::: warn A hint isn't a proof
"Longest piece" smells of a sliding window. But with negative numbers and a wanted sum, the window doesn't work any more: getting wider can make the sum smaller. So always ask: *when I move this end, does it surely get better or worse?* If not, take another tool.
:::

## One problem, from the first look to the end

*Given: prices, one per day, and a number k. How many connected pieces have a sum that's divisible by k?* (974)

**Understand:** numbers may be negative. n up to 30,000. We're looking for a number, not the pieces.

**By hand:** `[4, 5, 0, −2, −3, 1]`, k = 5. Pieces: [5], [0], [5, 0], [−2, −3], [0, −2, −3], [5, 0, −2, −3], and everything. Seven.

**Simple:** all beginnings, all ends:

```python
def slow(a, k):
    count = 0
    for l in range(len(a)):
        total = 0
        for r in range(l, len(a)):
            total += a[r]
            count += total % k == 0
    return count

print(slow([4, 5, 0, -2, -3, 1], 5))
```
```out
7
```

n² = 900 million steps. Too slow.

**Waste:** we add up the same pieces over and over. Medicine: running totals. Sum of the piece = `total[r] − total[l]`. It's divisible by k **exactly when both leave the same remainder**. So the question is now: *how many earlier totals had the same remainder as me?* "How many earlier ones" is a dict.

```python
from collections import Counter

def fast(a, k):
    seen, total, count = Counter({0: 1}), 0, 0
    for x in a:
        total = (total + x) % k
        count += seen[total]
        seen[total] += 1
    return count

print(fast([4, 5, 0, -2, -3, 1], 5), fast([5], 5), fast([], 5), fast([-1, 2, 9], 2))
```
```out
7 1 0 2
```

**Test:** don't trust, compare. The slow version is now your best friend:

```python
import random
random.seed(7)
for _ in range(2_000):
    a = [random.randint(-9, 9) for _ in range(random.randint(0, 12))]; k = random.randint(1, 7)
    assert slow(a, k) == fast(a, k), (a, k)
print("2,000 small random cases: the same every time")
```
```out
2,000 small random cases: the same every time
```

If the two ever differ, the message shows you a **tiny** example that goes wrong. That's worth more than an hour of staring.

## When nothing comes to mind

Try these questions, in this order. One of them nearly always helps.

1. **Can I sort it?** Does the order matter at all?
2. **Smaller:** what's the answer for n = 1, 2, 3? How do I get from n to n + 1?
3. **From the back:** what did the last step look like?
4. **Fix something:** if I already knew the middle, the largest one, the left end, would it be easy then?
5. **Turn it around:** count what is *not* allowed. Search from the goal to the start.
6. **Guess the answer:** could I *check* a guess quickly? Then binary search.
7. **What does it remind me of?** Which solved problem has the same shape?
8. **Leave a condition out.** Solve the easier one. Then bring the condition back.

::: tip The 30-minute rule
Struggle on your own for 30 minutes: really, with paper. Then read the solution, but only as far as the first idea that was missing. Close it. Go on alone. Write it again **the next day**, and once more **after a week**, from an empty file. That's how one solved problem turns into a tool.
:::

## Your notebook of mistakes

The best preparation isn't the 500th problem. It's a table like this one, after every problem you *couldn't* do:

| Problem | What I missed | The sign I should have seen |
|---|---|---|
| 974 | same remainder = divisible difference | "piece" + "sum" + negative numbers → running totals |
| 84 | the bar waits on the stack until something lower comes | "up to the next smaller one" |
| 875 | you can check a speed quickly | "smallest … so that" |

Read it before each interview. It's exactly your own gaps, collected by the best expert on them: you.

::: can I can …
- recite the six steps
- name a suitable tool when I hear n ≤ 20 and when I hear n ≤ 200,000
- name the medicine for five kinds of waste
- write a slow version and test the fast one against it
:::

::: quiz
Q: n is at most 16, "distribute the jobs so that …". What do you think of?
A: Bitmask: 2¹⁶ = 65,536 subsets.
Q: "Find the smallest load capacity so that everything is delivered in 5 days."
A: Binary search over the answer: a capacity is quickly checked, and more is never worse.
Q: "Longest connected piece with a sum of at most 100, all numbers positive." And what changes if some are negative?
A: Sliding window. With negative numbers it no longer works, because a longer piece can be smaller. Then: running totals and something sorted.
Q: Why start with the slow solution if you know you'll throw it away?
A: You don't throw it away. It shows that you've understood, it shows where the waste is, and it checks the fast one.
Q: What do you write into the notebook of mistakes?
A: Not the solution, but the **sign** you missed.
:::
