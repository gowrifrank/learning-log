# Recursion: the nested dolls
> A function that calls itself. Sounds like magic, but it's just a pile of paper.

::: story The doll in the doll
Asha has a wooden doll. Inside is a smaller one, in that one an even smaller one … "How many are there?" asks Bittu.

"I'll open mine," says Asha, "and give the rest to Bilal. He tells me how many are in there. Then I say: his number **plus one**." Bilal does the same with Chen, Chen with Devi. Devi's doll can't be opened. She says "one!" And then the answers come back: 1, 2, 3, 4.

Nobody knew the whole answer. Everyone just did **one tiny step** and trusted the next one.
:::

```python
def dolls(doll):
    if doll is None: return 0                          # 1. when do I stop?
    return 1 + dolls(doll["inside"])                   # 2. one step + a smaller problem

print(dolls({"inside": {"inside": {"inside": {"inside": None}}}}))
```
```out
4
```

Every recursion has exactly these two parts:

1. **The base case**: so small that the answer is clear at once.
2. **The step**: do a little yourself, give a **smaller** problem to yourself.

## One sheet of paper per call

What happens inside? For each open call, Python takes a sheet of paper and writes down the variables. The new sheet lies on top. When a call is finished, its sheet is thrown away, and the one below goes on. That's the **call stack**: a stack from chapter 46.

```python
def factorial(n, depth=0):
    print("  " * depth + f"factorial({n})")
    r = 1 if n <= 1 else n * factorial(n - 1, depth + 1)
    print("  " * depth + f"= {r}")
    return r

factorial(4)
```
```out
factorial(4)
  factorial(3)
    factorial(2)
      factorial(1)
      = 1
    = 2
  = 6
= 24
```

Going down (calling) and coming back (answering) are two different trips. Work can be done on the way **there** or on the way **back**. This makes a big difference:

```python
def down(n):
    if n: print(n, end=" "); down(n - 1)
def up(n):
    if n: up(n - 1); print(n, end=" ")

down(4); up(4); print()
```
```out
4 3 2 1 1 2 3 4
```

::: warn The pile isn't endless
Python allows about 1,000 sheets, then: `RecursionError: maximum recursion depth exceeded`. Either the base case is missing, or the problem is really that deep. `sys.setrecursionlimit(10**6)` helps, but for a chain of a million nodes a loop is safer.
:::

## How to believe in it

Beginners try to follow every call in their heads. After three levels, the head explodes. Do it like Asha instead:

> **Assume the function already works for every smaller problem.** What's still missing for mine?

Turning a text round: assume the rest is already turned round. Then the first letter just has to go to the end.

```python
def turn(s): return s if len(s) < 2 else turn(s[1:]) + s[0]
def total(x): return x if isinstance(x, int) else sum(total(y) for y in x)      # lists in lists in lists

print(turn("chai"), total([1, [2, [3, 4]], [[5]]]))
```
```out
iahc 15
```

`total` shows where recursion is **unbeatable**: when the *thing itself* is nested. Folders in folders, comments under comments, JSON, trees. A loop doesn't know how deep it goes. Recursion doesn't care.

## Many children: the call tree

`fib(n) = fib(n-1) + fib(n-2)` calls itself twice. It's a short formula with a terrible price:

```python
from functools import cache
calls = 0
def fib(n):
    global calls; calls += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)

@cache
def fast(n): return n if n < 2 else fast(n - 1) + fast(n - 2)

print(fib(25), "with", calls, "calls;", fast(25), "with", fast.cache_info().misses, "calls")
```
```out
75025 with 242785 calls; 75025 with 26 calls
```

```tree
5 4 3 3 2 2 1 | 3
```

These are the first three floors of `fib(5)`. The 3 appears twice already, and further down the 2 and the 1 even more often. The same work again and again. `@cache` writes down each answer. That's **dynamic programming** already, and it gets three chapters of its own (65–67).

**How expensive is a recursion?** Number of sheets × work per sheet.

| Shape | Example | Cost |
|---|---|---|
| one call, n − 1 | factorial | O(n) |
| one call, half | binary search | O(log n) |
| two calls, half, plus n work | merge sort | O(n log n) |
| two calls, n − 1 | towers, all subsets | O(2ⁿ) |
| with `@cache` | fib | number of *different* questions × work |

## The towers of Hanoi

Three rods, a tower of discs. Only one disc at a time, never a large one on a small one. Try it with 3. Now with recursion: *Assume I can already move a tower of n − 1.* Then: move the small tower out of the way, move the big disc, put the small tower on it. Done!

```python
def hanoi(n, a="A", b="B", c="C"):
    """from a to c, with b's help"""
    if n == 0: return []
    return hanoi(n - 1, a, c, b) + [a + c] + hanoi(n - 1, b, a, c)

print(hanoi(3)); print([len(hanoi(n)) for n in range(1, 9)])
```
```out
['AC', 'AB', 'CB', 'AC', 'BA', 'BC', 'AC']
[1, 3, 7, 15, 31, 63, 127, 255]
```

2ⁿ − 1 moves. In the legend, monks move 64 discs, one per second. That takes 585 **billion** years. O(2ⁿ) isn't a joke.

## Power in halves

3¹⁰⁰⁰ with 999 multiplications? Or: 3¹⁰⁰⁰ = (3⁵⁰⁰)². And 3⁵⁰⁰ = (3²⁵⁰)² …

```python
def power(x, n):
    if n == 0: return 1
    half = power(x, n // 2)                            # calculate only ONCE!
    return half * half * (x if n % 2 else 1)

print(power(3, 13), 3 ** 13, len(str(power(3, 1000))))
```
```out
1594323 1594323 478
```

Ten levels instead of 999. Whoever writes `power(x, n//2) * power(x, n//2)` calculates everything twice and has thrown away the whole gain.

## Without recursion

Every recursion can also be written with your own stack. That's necessary when it gets too deep:

```python
def total_loop(x):
    s, stack = 0, [x]
    while stack:
        y = stack.pop()
        if isinstance(y, int): s += y
        else: stack.extend(y)
    return s

print(total_loop([1, [2, [3, 4]], [[5]]]))
```
```out
15
```

::: job In the interview
Say these three sentences and everyone relaxes: *"The function returns … for the problem …"* · *"The base case is …"* · *"Assuming it works for the smaller one, I need …"*. And don't forget: the pile of paper is **space**. A recursion of depth n costs O(n) space.

| Problem | Idea |
|---|---|
| 509 Fibonacci, 70 Climbing Stairs | with cache |
| 50 Pow(x, n) | halves |
| 206 Reverse Linked List, recursively | work on the way back |
| 779 K-th Symbol in Grammar | who's my parent? |
| 104 Maximum Depth of Binary Tree | 1 + the larger one |
| 241 Different Ways to Add Parentheses | split at every sign |
| 341 Flatten Nested List Iterator | nested lists |
:::

::: can I can …
- [ ] name the two parts of a recursion
- [ ] explain the pile of paper and `RecursionError`
- [ ] say what "assume it already works" means, using the towers of Hanoi
- [ ] work out the cost: sheets × work
:::

::: quiz
Q: What happens with `def f(n): return n + f(n - 1)`?
A: The base case is missing. It goes on to −1, −2, … until `RecursionError`.
Q: `up(4)` prints 1 2 3 4, although it starts with 4. Why?
A: It calls the smaller one *first* and prints on the way back. The 4 has to wait until everyone else is finished.
Q: How many moves for 10 discs?
A: 2¹⁰ − 1 = 1,023.
Q: When is recursion better than a loop?
A: When the data is nested itself (trees, folders, JSON) or the problem splits into several smaller ones. For simple counting, a loop is better.
:::
