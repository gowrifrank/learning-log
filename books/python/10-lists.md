# Lists: a train of values
> The box you will use every single day.

::: story The queue at the stall
At 8:15 the express arrives. Asha comes first, then Bilal, then Chen. An old lady is let in at the front. Bilal remembers his suitcase and runs away. Two more people join at the back.

"How do you keep track?" asks Pixel.

"I look at the queue," says Meera. "It *is* the list."
:::

A **list** keeps many values in order, under one name.

```python
queue = ["Asha", "Bilal", "Chen"]
print(queue[0], queue[-1], len(queue))
queue.append("Devi")               # join at the back
queue.insert(0, "Old lady")        # step in at position 0
queue.remove("Bilal")              # this person leaves
print(queue)
first = queue.pop(0)               # serve the first one
print("serving", first, "| still waiting:", queue)
```
```out
Asha Chen 3
['Old lady', 'Asha', 'Chen', 'Devi']
serving Old lady | still waiting: ['Asha', 'Chen', 'Devi']
```

Positions and cutting (slices) work exactly as with strings: `queue[1]`, `queue[-2:]`, `queue[::-1]`. One big difference: a list **can be changed**.

```python
prices = [12, 20, 5]
prices[1] = 22                     # impossible with a string, normal with a list
print(prices, 22 in prices, prices.index(5), prices.count(12))
```
```out
[12, 22, 5] True 2 1
```

## Adding, removing, and what it costs

| Do | Code | Speed for a list of n |
|---|---|---|
| add at the back | `a.append(x)` | instant |
| take from the back | `a.pop()` | instant |
| read or change a place | `a[i]` | instant |
| put in at the front | `a.insert(0, x)` | slow: all others move |
| take from the front | `a.pop(0)` | slow: all others move |
| search | `x in a` | slow: looks at all |
| pour in another list | `a.extend(b)` | as long as b |
| throw away a value | `a.remove(x)` | slow |

Think of the queue: if somebody steps in at the front, *everybody* must take a step back. At the back, nobody moves. For a queue with fast ends there is `deque` (chapter 47).

::: warn append or extend?
```py
a = [1, 2]
a.append([3, 4])      # [1, 2, [3, 4]]   the whole box goes in as ONE thing
a = [1, 2]
a.extend([3, 4])      # [1, 2, 3, 4]     the contents are poured in
```
:::

## The great trap: two names, one list

```python
a = [1, 2, 3]
b = a                       # a second label on the SAME list
b.append(99)
print(a)                    # a has changed too!
c = a.copy()                # a real copy (a[:] and list(a) do the same)
c.append(100)
print(a, c)
print(a is b, a is c)       # "is": the very same thing?
```
```out
[1, 2, 3, 99]
[1, 2, 3, 99] [1, 2, 3, 99, 100]
True False
```

```svg
<svg viewBox="0 0 640 140" width="600" xmlns="http://www.w3.org/2000/svg" fill="none">
<g font-size="17" font-weight="700" text-anchor="middle">
<rect x="40" y="16" width="60" height="32" rx="6" fill="#20281d" stroke="#76b900" stroke-width="2"/><text x="70" y="38" fill="#b6e34b">a</text>
<rect x="40" y="58" width="60" height="32" rx="6" fill="#20281d" stroke="#76b900" stroke-width="2"/><text x="70" y="80" fill="#b6e34b">b</text>
<rect x="40" y="102" width="60" height="32" rx="6" fill="#20281d" stroke="#ffc53d" stroke-width="2"/><text x="70" y="124" fill="#ffc53d">c</text>
<path d="M104 32 220 46M104 74 220 56" stroke="#38d5e8" stroke-width="2.4"/><path d="M104 118h116" stroke="#ffc53d" stroke-width="2.4"/>
<rect x="224" y="32" width="190" height="36" rx="6" fill="#132a30" stroke="#38d5e8" stroke-width="2"/><text x="319" y="56" fill="#fff">1   2   3   99</text>
<rect x="224" y="100" width="230" height="36" rx="6" fill="#2b2412" stroke="#ffc53d" stroke-width="2"/><text x="339" y="124" fill="#fff">1   2   3   99   100</text></g>
<g font-size="13" fill="#9fab99"><text x="430" y="55">one list, two labels</text><text x="468" y="123">a list of its own</text></g></svg>
```

`b = a` copies the label, never the list. This is the same rule as in chapter 3. You only notice it now, because a list can change.

And one level deeper: `copy()` copies only the outer box.

```python
import copy
table = [[0, 0], [0, 0]]
flat = table.copy()
deep = copy.deepcopy(table)
table[0][0] = 7
print(flat, deep)

wrong = [[0] * 3] * 2               # twice the SAME row
wrong[0][0] = 5
right = [[0] * 3 for _ in range(2)] # a new row each time
right[0][0] = 5
print(wrong, right)
```
```out
[[7, 0], [0, 0]] [[0, 0], [0, 0]]
[[5, 0, 0], [5, 0, 0]] [[5, 0, 0], [0, 0, 0]]
```

::: key How to build a table of zeros
`[[0] * columns for _ in range(rows)]`. Never `[[0] * columns] * rows`. This one line will save you hours in dynamic programming.
:::

## Sorting

```python
times = [17, 5, 42, 8]
print(sorted(times), times)                    # a new list; the old one stays as it is
times.sort(reverse=True)                       # sorts in place and returns None
print(times)
words = ["banana", "fig", "apple"]
print(sorted(words, key=len))                  # by length
people = [("Asha", 31), ("Bilal", 25), ("Chen", 31)]
print(sorted(people, key=lambda p: (-p[1], p[0])))   # oldest first; same age: by name
```
```out
[5, 8, 17, 42] [17, 5, 42, 8]
[42, 17, 8, 5]
['fig', 'apple', 'banana']
[('Asha', 31), ('Chen', 31), ('Bilal', 25)]
```

| | `sorted(a)` | `a.sort()` |
|---|---|---|
| gives back | a new list | `None` |
| a itself | unchanged | sorted |

::: warn a = a.sort()
Now a is `None` and your list is gone. `sort`, `append`, `reverse`, `extend` change the list and return nothing.
:::

`key=` is a tool that says *by what* to sort. `lambda p: p[1]` means: "for a person p, take p[1]". A pair as key means "first by this, then by that".

## Do not saw off the branch you are sitting on

```python
numbers = [2, 4, 5, 6]
for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)            # the list slides under your feet
print(numbers)                       # 4 was jumped over!
numbers = [2, 4, 5, 6]
print([n for n in numbers if n % 2 != 0])       # better: build a new list
```
```out
[4, 5]
[5]
```

::: job In the interview
**"How does append stay fast?"** The list keeps empty places in reserve. When they are used up, Python makes a larger block and moves everything once. This happens so rarely that on average each append costs a constant time (*amortised O(1)*). Chapter 40 measures it.
:::

::: can I can…
- add, remove and find values in a list
- explain why `b = a` is not a copy
- build a table of zeros in the right way
- sort by two rules at once
:::

::: quiz
Q: a = [3, 1, 2]; b = a.sort(). What is b?
A: None. sort() changes a and returns nothing.
Q: a = [1, 2]; b = a; b[0] = 9. What is a?
A: [9, 2]. Both names point at the same list.
Q: Which end of a list is fast, and why?
A: The back. At the front all other elements must move by one place.
Q: How do you make a 3 × 4 table of zeros?
A: [[0] * 4 for _ in range(3)]
Q: Sort words by their last letter.
A: sorted(words, key=lambda w: w[-1])
:::
