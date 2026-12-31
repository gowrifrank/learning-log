# Greedy: always take the best one now
> Never look back, never regret. Sometimes that's brilliant. Sometimes it's wrong. You have to know which.

::: story Change at the stall
A customer pays 100 for a chai of 13. Bittu gives 87 back: 50, 20, 10, 5, 2. "How did you find the fewest coins so quickly?" asks Meera. "Always the largest one that still fits." He didn't try anything out and didn't take anything back.

"And if there were only coins of 1, 3 and 4, and you had to give 6?" Bittu: "4, 1, 1. Three coins." Meera: "3 and 3. Two." Bittu goes quiet.
:::

**Greedy** means: at each step take what looks best right now, and never change it again. That's fast and short. But it's only right if you can **prove** it.

```python
def greedy_change(coins, amount):
    out = []
    for c in sorted(coins, reverse=True):
        while amount >= c: out.append(c); amount -= c
    return out

print(greedy_change([1, 2, 5, 10, 20, 50], 87))
print(greedy_change([1, 3, 4], 6), "but 3 + 3 is better")
```
```out
[50, 20, 10, 5, 2]
[4, 1, 1] but 3 + 3 is better
```

For 1, 3, 4 you need dynamic programming (chapter 65). Remember this example. It's the best answer to "Are you sure greedy works here?"

## How do you know that it's right?

Two ways, and you only need to be able to say them in plain words:

1. **Exchange.** "Take any best solution. If it does something else at the first step, I can swap that for my choice and it doesn't get worse." Then my choice is allowed. And so on, step by step.
2. **Staying ahead.** "After every step I'm at least as far as anyone else could be."

And a third one, for beginners the best: **try to break it.** Write the slow version that tries everything, and compare the two on 1,000 small random examples. If they ever differ, greedy is wrong:

```python
import random
from functools import cache

def fewest(coins, amount):                               # slow but certain
    @cache
    def go(rest): return 0 if rest == 0 else 1 + min((go(rest - c) for c in coins if c <= rest), default=10**9)
    return go(amount)

random.seed(1)
for coins in ([1, 2, 5, 10, 20, 50], [1, 3, 4]):
    wrong = [a for a in range(1, 100) if len(greedy_change(coins, a)) != fewest(tuple(coins), a)]
    print(coins, "wrong at", wrong[:6])
```
```out
[1, 2, 5, 10, 20, 50] wrong at []
[1, 3, 4] wrong at [6, 10, 14, 18, 22, 26]
```

This trick (it's called *stress testing*) saves you hours in your whole life as a programmer.

## As many appointments as possible

*One table, many reservations with start and end. How many guests can you serve, one after the other?* What do you sort by?

| Idea | Counterexample |
|---|---|
| earliest start first | one sits from 9 to 22 |
| shortest first | the short one lies exactly across two long ones |
| **earliest end first** | none! |

Whoever leaves first leaves the most time for all the others. (Exchange: if a best solution starts with somebody else, I replace them with the one who leaves first. Nobody after that is disturbed.)

```python
def most_guests(tables):
    free, served = 0, []
    for start, end in sorted(tables, key=lambda t: t[1]):
        if start >= free: served.append((start, end)); free = end
    return served

print(most_guests([(9, 22), (9, 11), (10, 12), (11, 13), (12, 15), (14, 16)]))
```
```out
[(9, 11), (11, 13), (14, 16)]
```

## Jumping

*Each number says how far you may jump at most from here. Do you get to the end?* Don't try all jumps. Only remember **how far I could get so far**.

```python
def reaches(a):
    far = 0
    for i, jump in enumerate(a):
        if i > far: return False                         # I can't even get here
        far = max(far, i + jump)
    return True

def fewest_jumps(a):
    jumps = end = far = 0
    for i in range(len(a) - 1):
        far = max(far, i + a[i])
        if i == end: jumps += 1; end = far               # this jump is used up: I must jump again
    return jumps

print(reaches([2, 3, 1, 1, 4]), reaches([3, 2, 1, 0, 4]), fewest_jumps([2, 3, 1, 1, 4]))
```
```out
True False 2
```

## Once around with the van

*Petrol stations stand in a circle. At station i you get `gas[i]`, the way to the next one costs `cost[i]`. Where do you have to start to get all the way around?*

Trying every start: n². Greedy thought: if I start at A and get stuck before D, then **none** of the stations in between is a good start either. (At each of them I arrived with something in the tank, and even that wasn't enough.) So the next candidate is D itself.

```python
def start_at(gas, cost):
    if sum(gas) < sum(cost): return -1                   # there isn't enough petrol on the whole circle
    start = tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0: start, tank = i + 1, 0              # stuck: everything up to here is out
    return start

print(start_at([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), start_at([2, 3, 4], [3, 4, 3]))
```
```out
3 -1
```

## From both sides

*Children in a row, each with a mark. Everyone gets at least one sweet. Whoever has a better mark than their neighbour must get more than that neighbour. How few sweets are enough?* Two walks: once from the left (only look at the left neighbour), once from the right. Everyone takes the larger of the two numbers.

```python
def sweets(marks):
    n = len(marks); out = [1] * n
    for i in range(1, n):
        if marks[i] > marks[i - 1]: out[i] = out[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if marks[i] > marks[i + 1]: out[i] = max(out[i], out[i + 1] + 1)
    return out

print(sweets([1, 0, 2]), sweets([1, 3, 4, 5, 2, 1]))
```
```out
[2, 1, 2] [1, 2, 3, 4, 2, 1]
```

## The most famous greedy: short codes for frequent letters

Morse gave "e" a single dot because "e" is so frequent. **Huffman** (1952) found the best possible way: always take the two rarest and tie them together, until only one bundle is left. ZIP and JPEG both use it inside.

```python
import heapq
from collections import Counter

def huffman(text):
    h = [(n, i, {c: ""}) for i, (c, n) in enumerate(sorted(Counter(text).items()))]; heapq.heapify(h); i = len(h)
    while len(h) > 1:
        n1, _, a = heapq.heappop(h); n2, _, b = heapq.heappop(h)      # the two rarest
        heapq.heappush(h, (n1 + n2, i, {**{c: "0" + s for c, s in a.items()}, **{c: "1" + s for c, s in b.items()}})); i += 1
    return h[0][2]

code = huffman("masala chai masala")
print(dict(sorted(code.items(), key=lambda x: (len(x[1]), x[0]))))
print(sum(len(code[c]) for c in "masala chai masala"), "bits instead of", 8 * len("masala chai masala"))
```
```out
{'a': '11', ' ': '001', 'i': '000', 'l': '010', 'm': '011', 's': '100', 'c': '1010', 'h': '1011'}
49 bits instead of 144
```

## Greedy or dynamic programming?

| | Greedy | Dynamic programming (chapter 65) |
|---|---|---|
| decides | once, at once | tries all choices, remembers results |
| cost | usually O(n log n) | often O(n²) or O(n · amount) |
| needs | a proof | only a formula |
| example | table reservations | reservations **with different prices** |

The last line is important: as soon as every guest pays a different amount, "earliest end first" is no longer right. A small change in the question, a different method.

::: job In the interview
Say your greedy rule out loud, then **attack it yourself**: "Let me look for a counterexample." That impresses more than being right immediately.

| Problem | Greedy rule |
|---|---|
| 455 Assign Cookies | sort both, smallest cookie that's enough |
| 121 / 122 Buy and Sell Stock I, II | cheapest so far / take every rise |
| 860 Lemonade Change | give the large notes away first |
| 55 / 45 Jump Game I, II | how far could I get? |
| 134 Gas Station | stuck: start behind it |
| 135 Candy | from both sides |
| 435 Non-overlapping Intervals | earliest end first |
| 452 Minimum Arrows to Burst Balloons | shoot at the earliest end |
| 763 Partition Labels | last appearance of each letter |
| 406 Queue Reconstruction by Height | the tallest first |
| 402 Remove K Digits | greedy + stack (chapter 46) |
:::

::: can I can …
- [ ] say in one sentence what greedy is
- [ ] give an example where it's wrong
- [ ] explain "earliest end first" with the exchange argument
- [ ] test a greedy idea against a slow, certain version
:::

::: quiz
Q: Coins 1, 5, 10, 25 → greedy works. Coins 1, 10, 25 and the amount 30?
A: Greedy: 25 + 5 × 1 = 6 coins. Better: 10 + 10 + 10 = 3 coins. So no.
Q: Why isn't "shortest appointment first" right?
A: A short one from 10:50 to 11:10 destroys both 10–11 and 11–12. One instead of two.
Q: You have a greedy idea, but no proof. What do you do?
A: Write the slow version that tries everything, and compare the two on many small random examples. One difference is enough to throw it away.
Q: Every table reservation now has a price. Still "earliest end first"?
A: No. A long expensive guest can be worth more than three short cheap ones. That's dynamic programming.
:::
