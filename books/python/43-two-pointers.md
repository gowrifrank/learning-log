# Two pointers: two fingers on one list
> One finger left, one finger right. Together they save a whole loop.

::: story Closing the gap
Two samosas for exactly 50 rupees: which two from the price list, sorted from cheap to dear? Bilal tries every pair. Meera puts her left finger on the cheapest and her right one on the dearest. Together 62: too much. The right finger moves to a cheaper one. 46: too little. The left finger moves to a dearer one. 50!

Each finger only ever moves in one direction. When they meet, everything has been tried.
:::

## From both ends: the list is sorted

```python
def pair(a, goal):
    i, j, steps = 0, len(a) - 1, 0
    while i < j:
        steps += 1
        s = a[i] + a[j]
        if s == goal: return a[i], a[j], steps
        if s < goal: i += 1                    # too little: the small one must grow
        else: j -= 1                           # too much: the large one must shrink
    return None

prices = [8, 12, 15, 21, 26, 35, 38, 54]
print(pair(prices, 50), pair(prices, 10))
```
```out
(12, 38, 3) None
```

```array
8 12 15 21 26 35 38 54 | 0,7 | i=0 j=7
8 12 15 21 26 35 38 54 | 0,6 | i=0 j=6
8 12 15 21 26 35 38 54 | 1,6 | i=1 j=6
```

**Why is no pair missed?** That's the question interviewers love. If `a[i] + a[j]` is too small, then `a[i]` is too small together with *every* number that's left, because `a[j]` is the largest of them. So `a[i]` may be thrown out for good. The same holds the other way round. Each step throws out one number: at most n steps, **O(n)** instead of O(n²), and **O(1)** space.

## Three numbers: hold one, look for two

*Which three numbers add up to 0?* Sort, hold one, and look for the other two with two fingers:

```python
def three_sum(a):
    a, out = sorted(a), []
    for k in range(len(a) - 2):
        if k and a[k] == a[k - 1]: continue            # the same again: skip
        i, j = k + 1, len(a) - 1
        while i < j:
            s = a[k] + a[i] + a[j]
            if s < 0: i += 1
            elif s > 0: j -= 1
            else:
                out.append((a[k], a[i], a[j])); i += 1
                while i < j and a[i] == a[i - 1]: i += 1       # no trio twice
    return out

print(three_sum([-1, 0, 1, 2, -1, -4]))
```
```out
[(-1, -1, 2), (-1, 0, 1)]
```

O(n²) instead of O(n³). The hard part isn't the idea, it's **avoiding doubles**: skip equal neighbours, both for the held number and for the left finger.

## The water tank

Walls of different heights. Between which two does the most water fit? Water = width × the *lower* wall.

```python
def most_water(h):
    i, j, best = 0, len(h) - 1, 0
    while i < j:
        best = max(best, (j - i) * min(h[i], h[j]))
        if h[i] < h[j]: i += 1                          # always move the lower wall
        else: j -= 1
    return best

print(most_water([1, 8, 6, 2, 5, 4, 8, 3, 7]))
```
```out
49
```

Why always the lower one? With it, it can never get better: every other partner is nearer (less width), and the water never stands higher than this low wall. So it's finished.

## Rain between the walls

Now the famous one: how much rain stays on **all** the walls together? Above every place the water stands as high as the *lower* of the two: highest wall on the left, highest wall on the right.

```python
def rain(h):
    i, j, left, right, water = 0, len(h) - 1, 0, 0, 0
    while i < j:
        if h[i] < h[j]:
            left = max(left, h[i]); water += left - h[i]; i += 1
        else:
            right = max(right, h[j]); water += right - h[j]; j -= 1
    return water

print(rain([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
```
```out
6
```

```svg
<svg viewBox="0 0 520 170" xmlns="http://www.w3.org/2000/svg"><g fill="#76b900"><rect x="60" y="110" width="34" height="34"/><rect x="128" y="76" width="34" height="68"/><rect x="162" y="110" width="34" height="34"/><rect x="230" y="110" width="34" height="34"/><rect x="264" y="42" width="34" height="102"/><rect x="298" y="76" width="34" height="68"/><rect x="332" y="110" width="34" height="34"/><rect x="366" y="76" width="34" height="68"/><rect x="400" y="110" width="34" height="34"/></g><g fill="#3fa9f5"><rect x="94" y="110" width="34" height="34"/><rect x="162" y="76" width="34" height="34"/><rect x="196" y="76" width="34" height="68"/><rect x="230" y="76" width="34" height="34"/><rect x="332" y="76" width="34" height="34"/></g><text x="250" y="164" text-anchor="middle" font-size="13" fill="#888">green: walls · blue: 6 units of rain</text></svg>
```

The trick: if the left wall is lower than the right one, we already know enough about the left place. On the right there *is* something higher, no matter what's in between.

## Same direction: reader and writer

You know this pair from chapter 40: one finger reads, one writes. The most useful pattern for "remove this from the list, without a new list":

```python
def without_doubles(a):
    """a is sorted. Afterwards the first k places hold every value once."""
    w = 0
    for x in a:
        if w == 0 or x != a[w - 1]:
            a[w] = x; w += 1
    return w

a = [1, 1, 2, 3, 3, 3, 7]
k = without_doubles(a); print(k, a[:k])
```
```out
4 [1, 2, 3, 7]
```

## Two lists, one finger each

Merging two sorted lists, comparing two texts, finding what's common to two calendars: one finger on each list, and the *smaller* one always moves on.

```python
def merge(a, b):
    i = j = 0; out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]: out.append(a[i]); i += 1
        else: out.append(b[j]); j += 1
    return out + a[i:] + b[j:]                          # one of the two is empty

print(merge([1, 4, 9], [2, 3, 10, 12]))
```
```out
[1, 2, 3, 4, 9, 10, 12]
```

This is the heart of merge sort (chapter 50).

## Slow and fast

A tortoise takes one step, a hare two. In a circle the hare catches up with the tortoise. So you can find a circle in a chain without writing anything down. More about this in chapter 48.

::: tip Which kind do I need?
| In the question | Fingers |
|---|---|
| sorted, "find a pair" | from both ends |
| palindrome, "reverse" | from both ends |
| "in place", "remove", "move" | reader and writer |
| two sorted lists | one on each |
| "longest / shortest **piece** with …" | sliding window, next chapter |
| circle in a chain, middle of a chain | slow and fast |
:::

::: job Problems for practice
| Problem | Idea |
|---|---|
| 167 Two Sum II (sorted) | both ends |
| 15 3Sum, 16 3Sum Closest, 18 4Sum | hold, then both ends |
| 11 Container With Most Water | move the lower one |
| 42 Trapping Rain Water | the lower side is already decided |
| 26 / 27 / 283 | reader and writer |
| 75 Sort Colors | three fingers: small, now, large |
| 977 Squares of a Sorted Array | both ends, fill from behind |
:::

::: can I can …
- [ ] explain why the two fingers never miss a pair
- [ ] solve 3Sum without doubles
- [ ] say why the lower wall moves
- [ ] tell the five kinds apart
:::

::: quiz
Q: What must hold so that two fingers from both ends find a sum?
A: The list must be sorted. Otherwise you don't know which finger should move.
Q: The list isn't sorted, and you're asked for the original positions. Two fingers or a dict?
A: The dict (Two Sum from chapter 42): O(n), and sorting would mix up the positions.
Q: Why is it `i < j` and not `i <= j`?
A: Because the pair needs two different items. With `i == j` you'd take the same one twice.
Q: How much space does "reader and writer" need?
A: O(1): it writes into the same list.
:::
