# Search trees: smaller to the left, larger to the right
> Binary search that can grow.

::: story The library
In the library a sign hangs at every shelf: "Smaller numbers to the left, larger ones to the right." You ask at the first shelf, go left, ask, go right … After four signs you're standing in front of your book. And a new book? Follow the signs until there's an empty place. Put it there. Nobody has to move.
:::

The rule for **every** node: everything on the left is smaller, everything on the right is larger. Not only the children, but the **whole** side! That's a **binary search tree**, BST for short.

```python
class Node:
    def __init__(self, val, left=None, right=None): self.val, self.left, self.right = val, left, right

def add(n, x):
    if not n: return Node(x)
    if x < n.val: n.left = add(n.left, x)
    elif x > n.val: n.right = add(n.right, x)
    return n

def has(n, x):
    while n and n.val != x: n = n.left if x < n.val else n.right
    return n is not None

def ino(n): return ino(n.left) + [n.val] + ino(n.right) if n else []

root = None
for x in [8, 3, 10, 1, 6, 14, 4, 7, 13]: root = add(root, x)
print(ino(root), has(root, 7), has(root, 5))
```
```out
[1, 3, 4, 6, 7, 8, 10, 13, 14] True False
```

```tree
8 3 10 1 6 _ 14 _ _ 4 7 _ _ 13 _ | 8,3,6,7
```

Coloured: the way to 7. Four looks instead of nine. And **in-order comes out sorted**: remember this sentence. It solves a dozen problems.

## Taking out: the three cases

| The node has … | Do this |
|---|---|
| no child | simply gone |
| one child | the child moves up |
| two children | fetch the **smallest one on the right**; it takes the place |

```python
def remove(n, x):
    if not n: return None
    if x < n.val: n.left = remove(n.left, x)
    elif x > n.val: n.right = remove(n.right, x)
    elif not n.left: return n.right
    elif not n.right: return n.left
    else:
        m = n.right
        while m.left: m = m.left                       # the next larger one
        n.val = m.val; n.right = remove(n.right, m.val)
    return n

for x in (4, 14, 8): root = remove(root, x)
print(ino(root), "new root:", root.val)
```
```out
[1, 3, 6, 7, 10, 13] new root: 10
```

Why the smallest one on the right? It's larger than everyone on the left and smaller than all the others on the right. Only it (or the largest one on the left) fits there without breaking the rule.

## The trap: is it really a search tree?

Looking only at the children isn't enough. In this tree every child is right, and it's still wrong: the 4 is on the right of 5.

```tree
5 3 8 _ _ 4 9 | 4
```

So everyone gets **limits** from above:

```python
def ok(n, low=float("-inf"), high=float("inf")):
    return not n or (low < n.val < high and ok(n.left, low, n.val) and ok(n.right, n.val, high))

print(ok(root), ok(Node(5, Node(3), Node(8, Node(4), Node(9)))))
```
```out
True False
```

## The k-th smallest, without making everything

In-order goes from small to large. So walk, and stop at k. With a stack of your own you can stop at any time:

```python
def in_order(n):
    stack = []
    while stack or n:
        while n: stack.append(n); n = n.left           # as far left as possible
        n = stack.pop(); yield n.val
        n = n.right

from itertools import islice
print(list(islice(in_order(root), 3)))
```
```out
[1, 3, 6]
```

## When a tree falls over

What if the numbers arrive already sorted? 1, 2, 3, 4 … Each one goes to the right. The tree becomes a **chain**, and O(log n) becomes O(n).

```python
def height(n):
    h, line = 0, [n] if n else []
    while line: h += 1; line = [c for x in line for c in (x.left, x.right) if c]
    return h

import random
random.seed(1); a = list(range(500)); chain = mixed = None
for x in a: chain = add(chain, x)
random.shuffle(a)
for x in a: mixed = add(mixed, x)
print("sorted:", height(chain), " mixed:", height(mixed), " best possible:", (500).bit_length())
```
```out
sorted: 500  mixed: 18  best possible: 9
```

That's why real libraries use trees that **straighten themselves up**:

| Tree | Idea | Where |
|---|---|---|
| **AVL** | left and right differ in height by at most 1 | when there's a lot of searching |
| **Red-black** | colours keep the longest way at most twice the shortest | Java `TreeMap`, C++ `std::map` |
| **B-tree** | hundreds of keys per node, very flat | almost every database |

They all use the same move, the **rotation**: a child becomes the parent, and the order stays.

```python
def rotate_right(n):
    l = n.left
    n.left, l.right = l.right, n                       # its right side fits exactly under me on the left
    return l

t = rotate_right(Node(3, Node(2, Node(1)))); print(t.val, ino(t), height(t))
```
```out
2 [1, 2, 3] 2
```

You practically never have to write an AVL tree in an interview. But know what a rotation does and why it's necessary.

## In Python: SortedList

Python has no search tree on board. Three ways out:

| Need | Take |
|---|---|
| only the smallest | `heapq` (next chapter) |
| sorted, changes rarely | list + `bisect` |
| sorted, many changes | `SortedList` from the package `sortedcontainers` (available on LeetCode) |

`SortedList` can do `add`, `remove`, `[k]` and `bisect`, each about O(log n) in practice. It has no tree inside, but many short lists: the processor likes that better.

## Building from a sorted list

The middle one becomes the root. Left and right the same again. The tree is perfectly balanced:

```python
def balanced(a):
    if not a: return None
    m = len(a) // 2
    return Node(a[m], balanced(a[:m]), balanced(a[m + 1:]))

print(height(balanced(list(range(500)))))
```
```out
9
```

::: job Problems for practice
| Problem | Idea |
|---|---|
| 700 Search, 701 Insert, 450 Delete | the basic moves |
| 98 Validate BST | limits from above |
| 230 Kth Smallest | in-order and stop |
| 235 Lowest Common Ancestor of a BST | go down until the two part ways |
| 108 Sorted Array to BST | the middle is the root |
| 173 BST Iterator | in-order with your own stack |
| 99 Recover BST | in-order: where does it fall? |
| 729 My Calendar I | `SortedList` + bisect |
| 220 Contains Duplicate III | window + `SortedList` |
:::

::: can I can …
- draw the way to a number
- take out a node with two children
- explain why comparing only the children isn't enough
- say when a search tree becomes slow and what helps
:::

::: quiz
Q: In which order do you walk to get the numbers from large to small?
A: In-order the other way round: right, me, left.
Q: Dict or search tree?
A: The dict finds single keys faster (O(1)). The tree keeps order: next larger one, everything between 10 and 20, smallest, largest.
Q: Why do databases use B-trees rather than binary trees?
A: Every step down means fetching a page from the disk. With hundreds of keys per node, three or four steps are enough for hundreds of millions of rows.
Q: You insert 1 to 1,000 in order into a simple search tree. How high is it?
A: 1,000. It's a chain.
:::
