# Intervals: from when until when
> Appointments, bookings, shifts. Sort by the start, and half of the work is done.

::: story The shift plan
Six helpers have written down when they have time: Asha 9–12, Bilal 11–14, Chen 16–18, Devi 13–15 … Raju has three questions. *When is somebody there? When is nobody there? And how many stand on each other's feet at most?*

Meera draws a line for each one below the other. "Now you can simply see it."
:::

```svg
<svg viewBox="0 0 640 190" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g stroke="#555" stroke-width="1"><path d="M60 20V160M120 20V160M180 20V160M240 20V160M300 20V160M360 20V160M420 20V160M480 20V160M540 20V160M600 20V160"/></g>
<g fill="#888" text-anchor="middle"><text x="60" y="178">9</text><text x="120" y="178">10</text><text x="180" y="178">11</text><text x="240" y="178">12</text><text x="300" y="178">13</text><text x="360" y="178">14</text><text x="420" y="178">15</text><text x="480" y="178">16</text><text x="540" y="178">17</text><text x="600" y="178">18</text></g>
<g fill="#76b900"><rect x="60" y="28" width="180" height="18" rx="4"/><rect x="180" y="54" width="180" height="18" rx="4"/><rect x="300" y="80" width="120" height="18" rx="4"/><rect x="480" y="106" width="120" height="18" rx="4"/></g>
<g fill="#111"><text x="68" y="42">Asha</text><text x="188" y="68">Bilal</text><text x="308" y="94">Devi</text><text x="488" y="120">Chen</text></g>
<g fill="#f2a900"><rect x="60" y="136" width="360" height="12" rx="4"/><rect x="480" y="136" width="120" height="12" rx="4"/></g>
</svg>
```

## When do two overlap?

Don't list all the cases (starts before, ends inside, lies completely inside …). Ask the other way round: when do they **not** overlap? If one is over before the other begins.

```python
def overlap(a, b):
    return a[0] < b[1] and b[0] < a[1]

print(overlap((9, 12), (11, 14)), overlap((9, 12), (12, 14)), overlap((9, 18), (11, 12)))
```
```out
True False True
```

::: warn The first question back: does touching count?
Is 9–12 and 12–14 an overlap? For meetings no (`<`), for "merge the times" yes (`<=`). Always ask in the interview. Half of all mistakes with intervals are this one sign.
:::

## 1. Merging

*When is somebody there?* Sort by the start. Then the next one can only touch the **last** block, never an earlier one.

```python
def merge(times):
    out = []
    for s, e in sorted(times):
        if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)      # it touches: make the block longer
        else: out.append([s, e])                                         # gap: new block
    return out

helpers = [(9, 12), (16, 18), (11, 14), (13, 15)]
print(merge(helpers))
```
```out
[[9, 15], [16, 18]]
```

Why `max`? Because a short one can lie completely inside a long one: (9, 18) and then (10, 11). Without `max` the block would shrink.

And *when is nobody there?* Just the gaps between the blocks:

```python
def gaps(times, opens, closes):
    out, t = [], opens
    for s, e in merge(times):
        if s > t: out.append([t, s])
        t = max(t, e)
    return out + ([[t, closes]] if t < closes else [])

print(gaps(helpers, 8, 20))
```
```out
[[8, 9], [15, 16], [18, 20]]
```

This is exactly how a calendar finds a free slot for five people: merge all their appointments, take the gaps.

## 2. Pushing in a new one

*The list is already sorted and without overlaps. A new one arrives.* Three parts: everything completely before, everything that touches (melt it together), everything completely after.

```python
def insert(times, new):
    s, e = new
    before = [t for t in times if t[1] < s]
    after = [t for t in times if t[0] > e]
    for t in times[len(before):len(times) - len(after)]: s, e = min(s, t[0]), max(e, t[1])
    return before + [[s, e]] + after

print(insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]))
```
```out
[[1, 2], [3, 10], [12, 16]]
```

## 3. How many at the same time?

*How many tables does Raju need?* Or: how many meeting rooms. The most beautiful trick of this chapter is the **sweep line**: forget who is who. There are only events. Somebody comes: +1. Somebody goes: −1. Sort the events, count along.

```python
def most_at_once(times):
    events = sorted([(s, 1) for s, e in times] + [(e, -1) for s, e in times])
    now = most = 0
    for when, change in events: now += change; most = max(most, now)
    return most

guests = [(9, 12), (11, 14), (13, 15), (11, 12), (12, 13)]
print(most_at_once(guests))
```
```out
3
```

(At the same time, −1 comes before +1 when sorting. So at 12 o'clock somebody leaves first, then the next one sits down. That's what we want.)

The same with a heap, if you also want to know **who sits where**. In the heap: when does each table become free?

```python
import heapq

def seat(times):
    free, plan, tables = [], [], 0
    for s, e in sorted(times):
        if free and free[0][0] <= s: _, t = heapq.heappop(free)          # the earliest free table
        else: tables += 1; t = tables                                    # none free: a new one
        heapq.heappush(free, (e, t)); plan.append((s, e, f"table {t}"))
    return tables, plan

n, plan = seat(guests); print(n); print(*plan, sep="\n")
```
```out
3
(9, 12, 'table 1')
(11, 12, 'table 2')
(11, 14, 'table 3')
(12, 13, 'table 1')
(13, 15, 'table 2')
```

## 4. Throwing out as few as possible

*How many must go so that nobody overlaps any more?* That's "as many as possible" from the last chapter: sort by the **end**.

```python
def throw_out(times):
    out, free = 0, float("-inf")
    for s, e in sorted(times, key=lambda t: t[1]):
        if s >= free: free = e
        else: out += 1
    return out

print(throw_out([(1, 2), (2, 3), (3, 4), (1, 3)]), throw_out([(1, 2), (1, 2), (1, 2)]))
```
```out
1 2
```

So the big question with intervals is always: **sort by start or by end?**

| You want to … | Sort by |
|---|---|
| merge, find gaps, push in | start |
| keep as many as possible, burst balloons | **end** |
| count how many at the same time | events (both) |

## 5. Two lists against each other

*When do both of us have time?* Two fingers (chapter 43). The shared time is `max(starts)` to `min(ends)`. Then the one that ends first moves on:

```python
def both_free(a, b):
    i = j = 0; out = []
    while i < len(a) and j < len(b):
        s, e = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if s < e: out.append([s, e])
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return out

print(both_free([[8, 10], [12, 15], [17, 20]], [[9, 13], [14, 18]]))
```
```out
[[9, 10], [12, 13], [14, 15], [17, 18]]
```

## A calendar that says no

*Bookings arrive one after the other. Accept only if nothing overlaps.* With a sorted list and `bisect` you only have to look at the two neighbours:

```python
from bisect import bisect_right

class Calendar:
    def __init__(self): self.a = []
    def book(self, s, e):
        i = bisect_right(self.a, (s, e))
        if i and self.a[i - 1][1] > s or i < len(self.a) and self.a[i][0] < e: return False
        self.a.insert(i, (s, e)); return True

c = Calendar(); print([c.book(*x) for x in ((10, 20), (15, 25), (20, 30), (5, 10), (8, 11))])
```
```out
[True, False, True, True, False]
```

::: fun The skyline
Every house is an interval with a height. Which outline do you see from far away? A sweep line with a heap: at every edge of a house you ask "who's the tallest right now?". That's LeetCode 218, one of the most famous hard problems. You already know all the parts.
:::

::: job In the interview
Always the same first three sentences: "Are they sorted? Does touching count? May a start equal an end?" Then draw four lines below each other.

| Problem | Idea |
|---|---|
| 252 Meeting Rooms | sort, compare neighbours |
| 56 Merge Intervals | sort by the start, last block |
| 57 Insert Interval | before, touching, after |
| 253 Meeting Rooms II | events or heap |
| 435 Non-overlapping Intervals | sort by the end |
| 452 Minimum Number of Arrows to Burst Balloons | the same, touching counts |
| 986 Interval List Intersections | two fingers |
| 729 / 731 My Calendar I, II | bisect / events |
| 1094 Car Pooling | events with number of people |
| 759 Employee Free Time | merge everyone, take the gaps |
| 218 The Skyline Problem | sweep line + heap |
:::

::: can I can …
- write "do they overlap?" in a single line
- merge intervals and explain the `max`
- count with +1 and −1 how many are there at the same time
- say when to sort by start and when by end
:::

::: quiz
Q: Write the condition for "a and b do not overlap".
A: `a[1] <= b[0] or b[1] <= a[0]`: one is over before the other begins.
Q: Merge (1, 10), (2, 3), (4, 5). What happens without the `max`?
A: The block would become (1, 3), then (4, 5) would be a new one. Wrong: everything lies inside (1, 10).
Q: 100,000 bookings, times between 0 and 1,000. How do you find the fullest moment without sorting?
A: Array with 1,001 places, `+1` at the start, `−1` at the end, then the running sum (the difference trick from chapter 45): O(n + 1,000).
Q: Why is only the last block interesting when merging?
A: Because of the sorting. The new one starts later than all the others, and the blocks before the last one ended before the last one even began.
:::
