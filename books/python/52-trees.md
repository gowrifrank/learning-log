# Trees: a family with no secrets
> One at the top, children below, and every child is the head of a small tree itself.

::: story The family tree
Meera draws her family. At the top great-grandmother, below her two children, below them grandchildren … "Computer trees grow upside down," she says. "The root is at the top, the leaves are at the bottom."

"How many people are there?" asks Bittu. Meera thinks of the dolls. "Great-grandmother asks her two children: *how many are there with you?* Then she adds one." **A tree is recursion you can draw.**
:::

| Word | Means |
|---|---|
| **root** | the one at the top, has no parent |
| **leaf** | has no children |
| **depth** | steps from the root down to me |
| **height** | steps from me down to the lowest leaf |
| **binary tree** | everyone has at most two children: left and right |

You see trees every day: folders on a disk, the HTML of a web page, comments and replies, the menu of a restaurant, the parts of a robot arm.

```python
class Node:
    def __init__(self, val, left=None, right=None): self.val, self.left, self.right = val, left, right

def make(xs):
    """level by level, None = nobody there (as on LeetCode)"""
    it = iter(xs); root = Node(next(it)); line = [root]
    for n in line:                                     # the list grows while we walk through it
        for side in ("left", "right"):
            v = next(it, None)
            if v is not None: setattr(n, side, Node(v)); line.append(getattr(n, side))
    return root

root = make([8, 3, 10, 1, 6, None, 14])
print(root.left.right.val, root.right.left)
```
```out
6 None
```

```tree
8 3 10 1 6 _ 14
```

## Four ways to walk through

**In depth**, with recursion. The only difference: *when* do I say my own name?

```python
def pre(n):  return [n.val] + pre(n.left) + pre(n.right) if n else []       # me, left, right
def ino(n):  return ino(n.left) + [n.val] + ino(n.right) if n else []       # left, me, right
def post(n): return post(n.left) + post(n.right) + [n.val] if n else []     # left, right, me

print("pre ", pre(root)); print("in  ", ino(root)); print("post", post(root))
```
```out
pre  [8, 3, 1, 6, 10, 14]
in   [1, 3, 6, 8, 10, 14]
post [1, 6, 3, 14, 10, 8]
```

| Order | Good for |
|---|---|
| **pre**: me first | copying, saving, printing a table of contents |
| **in**: me in the middle | search trees: comes out **sorted** (next chapter) |
| **post**: children first | size of folders, deleting: first the inside, then the folder |

**In breadth**, with a queue, floor by floor:

```python
from collections import deque

def floors(root):
    out, q = [], deque([root] if root else [])
    while q:
        out.append([n.val for n in q])
        for _ in range(len(q)):                        # exactly the people of this floor
            n = q.popleft()
            q.extend(c for c in (n.left, n.right) if c)
    return out

print(floors(root), "seen from the right:", [f[-1] for f in floors(root)])
```
```out
[[8], [3, 10], [1, 6, 14]] seen from the right: [8, 10, 14]
```

(`pre` and friends build many small lists. That's easy to read, but for a very large tree better write into *one* list.)

## The pattern: ask the children, add your own bit

```python
def height(n): return 1 + max(height(n.left), height(n.right)) if n else 0
def size(n):   return 1 + size(n.left) + size(n.right) if n else 0
def mirror(n):
    if n: n.left, n.right = mirror(n.right), mirror(n.left)
    return n
def same(a, b): return a is b or bool(a and b and a.val == b.val and same(a.left, b.left) and same(a.right, b.right))

print(height(root), size(root), floors(mirror(make([8, 3, 10, 1, 6, None, 14]))), same(root, make([8, 3, 10])))
```
```out
3 6 [[8], [10, 3], [14, 6, 1]] False
```

Half of all tree problems look like this. Three questions:

1. What does the empty tree answer? (0, True, None, …)
2. What do I need to know from my children?
3. What do I do with it?

## Return one thing, remember another

*The longest way between any two nodes (the diameter).* It may turn at any node: down on the left, down on the right. But to my parent I may only report **one** side, because a way doesn't split.

```python
def diameter(root):
    best = 0
    def deep(n):
        nonlocal best
        if not n: return 0
        l, r = deep(n.left), deep(n.right)
        best = max(best, l + r)                        # the way that turns here
        return 1 + max(l, r)                           # for my parent: only one side
    deep(root); return best

def best_path(root):
    best = float("-inf")
    def gain(n):
        nonlocal best
        if not n: return 0
        l, r = max(0, gain(n.left)), max(0, gain(n.right))     # a bad side: leave it out
        best = max(best, n.val + l + r)
        return n.val + max(l, r)
    gain(root); return best

print(diameter(root), best_path(make([-10, 9, 20, None, None, 15, 7])))
```
```out
4 42
```

`best_path` is a "Hard" on LeetCode, and it's the same function with three changed words. Learn the pattern, not the solutions.

## The lowest common ancestor

Who's the youngest person that both have as an ancestor? Every node asks left and right: "Is one of the two with you?" If both sides say yes, it's me.

```python
def ancestor(n, a, b):
    if not n or n.val in (a, b): return n
    l, r = ancestor(n.left, a, b), ancestor(n.right, a, b)
    return n if l and r else l or r

print(ancestor(root, 1, 6).val, ancestor(root, 1, 14).val, ancestor(root, 3, 6).val)
```
```out
3 8 3
```

## Down the path

Sometimes the *parent* has to tell the *child* something: the sum so far, the path so far, the allowed limits.

```python
def paths(n, goal, way=()):
    if not n: return []
    way, goal = way + (n.val,), goal - n.val
    if not n.left and not n.right: return [way] if goal == 0 else []
    return paths(n.left, goal, way) + paths(n.right, goal, way)

print(paths(make([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, 5, 1]), 22))
```
```out
[(5, 4, 11, 2), (5, 8, 4, 5)]
```

::: tip From above or from below?
**From below** (return value): height, size, diameter, balanced? **From above** (extra argument): path sum, limits, depth. If you know which one it is, half of the problem is solved.
:::

## Put away and build again

To save a tree, write it down in pre-order, with a sign for "nobody here". Then it can be built up again without any doubt:

```python
def save(n): return f"{n.val},{save(n.left)},{save(n.right)}" if n else "#"
def load(text):
    it = iter(text.split(","))
    def build():
        v = next(it)
        return None if v == "#" else Node(int(v), build(), build())
    return build()

print(save(root)); print(same(root, load(save(root))))
```
```out
8,3,1,#,#,6,#,#,10,#,14,#,#
True
```

::: job Problems for practice
| Problem | Kind |
|---|---|
| 104 Maximum Depth, 226 Invert, 100 Same Tree, 101 Symmetric | from below |
| 543 Diameter, 110 Balanced, 124 Maximum Path Sum | return one thing, remember another |
| 112 / 113 Path Sum, 129 Sum Root to Leaf | from above |
| 102 Level Order, 199 Right Side View, 103 Zigzag | floors |
| 236 Lowest Common Ancestor | both sides say yes |
| 105 Construct from Preorder and Inorder | the first is the root, the dict says where |
| 297 Serialize and Deserialize | with signs for "nobody" |
| 437 Path Sum III | prefix sum + dict on the path! |
:::

::: can I can …
- [ ] say what comes out in pre-, in- and post-order for a small tree
- [ ] write `floors` with a queue
- [ ] answer the three questions for "is this tree balanced?"
- [ ] explain why `diameter` returns something else than it's looking for
:::

::: quiz
Q: A tree has only one node. What's `height`, what's `diameter` here?
A: `height` 1 (counted in nodes), `diameter` 0 (counted in steps). Always ask in an interview what's being counted.
Q: How much time does walking through a tree with n nodes take, and how much space?
A: O(n) time. Space: as much as the tree is high: O(log n) if it's nicely spread, O(n) if it's a chain.
Q: You want to delete a folder with everything in it. Which order?
A: Post: first the contents, then the folder.
Q: Why does `floors` use `for _ in range(len(q))`?
A: Because new children join the queue while running. The length at the start says exactly how many belong to this floor.
:::
