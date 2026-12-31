# Linked lists: a treasure hunt
> Every note tells you where the next one lies.

::: story The treasure hunt
For Asha's birthday Meera hides notes. The first one says "look under the bench". There's a present, and a note: "look behind the clock". And so on, until a note says "the end".

Want to slip in another station? Hide a new note and change **one** old one. Nobody has to move all the others. But "go to station 7 straight away" doesn't work: you have to walk through 1 to 6.
:::

```python
class Node:
    def __init__(self, val, next=None): self.val, self.next = val, next

def make(xs):
    head = None
    for x in reversed(xs): head = Node(x, head)
    return head

def show(n):
    out = []
    while n: out.append(str(n.val)); n = n.next
    return " → ".join(out) or "empty"

print(show(make([4, 8, 15, 16])))
```
```out
4 → 8 → 15 → 16
```

| | array (list) | linked list |
|---|---|---|
| item number i | **O(1)** | O(n) |
| insert at the front | O(n) | **O(1)** |
| insert after a node I'm holding | O(n) | **O(1)** |
| memory | side by side, fast | scattered, slow for the processor |

Be honest: in everyday Python you'll hardly ever build one. The list almost always wins, because the processor loves things that lie side by side. But linked lists are inside `deque`, `OrderedDict`, caches (chapter 71), and they're popular in interviews, because they show whether somebody can handle references cleanly. Every tree and every graph is built the same way.

## Turning round: the most important one

Three names: *before, now, next*. Draw it once with arrows!

```python
def reverse(head):
    before = None
    while head:
        after = head.next                              # 1. remember, or it's lost
        head.next = before                             # 2. turn the arrow
        before, head = head, after                     # 3. one step on
    return before

print(show(reverse(make([1, 2, 3, 4]))))
```
```out
4 → 3 → 2 → 1
```

```layers
start | None    1 → 2 → 3 → 4
after step 1 | None ← 1    2 → 3 → 4
after step 2 | None ← 1 ← 2    3 → 4
at the end | None ← 1 ← 2 ← 3 ← 4   (before stands at 4)
```

::: warn The order
If you turn the arrow *before* you've remembered `after`, the rest of the list is gone for good. No other mistake is made more often here.
:::

## The dummy: a head that nobody sees

Removing the first node is a special case … unless there's always something in front of it. So put a false note at the front:

```python
def remove(head, val):
    dummy = p = Node(0, head)
    while p.next:
        if p.next.val == val: p.next = p.next.next     # jump over it
        else: p = p.next
    return dummy.next

print(show(remove(make([7, 7, 1, 7, 2]), 7)), "|", show(remove(make([7]), 7)))
```
```out
1 → 2 | empty
```

The dummy also makes merging short:

```python
def merge(a, b):
    dummy = p = Node(0)
    while a and b:
        if a.val <= b.val: p.next, a = a, a.next
        else: p.next, b = b, b.next
        p = p.next
    p.next = a or b                                    # hang on what's left
    return dummy.next

print(show(merge(make([1, 4, 9]), make([2, 3, 10]))))
```
```out
1 → 2 → 3 → 4 → 9 → 10
```

## Tortoise and hare

The tortoise takes one step, the hare two.

**The middle:** when the hare is at the end, the tortoise is in the middle.

**A circle?** If the list runs in a circle, the hare comes round again and catches the tortoise. If it doesn't, the hare reaches the end.

```python
def middle(head):
    slow = fast = head
    while fast and fast.next: slow, fast = slow.next, fast.next.next
    return slow.val

def circle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:                               # caught: there's a circle
            slow = head                                # one starts again from the front
            while slow is not fast: slow, fast = slow.next, fast.next
            return slow.val
    return None

print(middle(make([1, 2, 3, 4, 5])), middle(make([1, 2, 3, 4])))
ring = make([1, 2, 3, 4, 5]); ring.next.next.next.next.next = ring.next.next         # 5 points back to 3
print(circle_start(ring), circle_start(make([1, 2])))
```
```out
3 3
3 None
```

**Why does the second trick work?** From the start to the circle: `a` steps. From there to the meeting point: `b` steps. The tortoise has walked a + b, the hare twice as much. So the difference, a + b, is a whole number of rounds. If the tortoise now walks another `a` steps from the meeting point, it has gone a whole number of rounds since the start of the circle: it stands exactly at the start of the circle. The other one, starting at the front, gets there after `a` steps too. They meet there.

## The n-th from the end

Two fingers with a gap of n. When the front one is at the end, the back one stands at the right place: one single walk.

```python
def drop_nth_last(head, n):
    dummy = back = Node(0, head); front = head
    for _ in range(n): front = front.next
    while front: back, front = back.next, front.next
    back.next = back.next.next
    return dummy.next

print(show(drop_nth_last(make([1, 2, 3, 4, 5]), 2)), "|", show(drop_nth_last(make([1]), 1)))
```
```out
1 → 2 → 3 → 5 | empty
```

## Many tools, one problem

*Is the chain a palindrome, with O(1) space?* Find the middle (hare), turn the second half round (reverse), compare with two fingers. *Reorder the list 1, n, 2, n−1, …?* Middle, turn, merge like a zip. Hard list problems are mostly **three easy ones in a row**.

::: job In the interview
**Draw arrows.** Really, on paper or on the board. Then test four cases: empty list, one node, two nodes, change right at the front.

| Problem | Tools |
|---|---|
| 206 Reverse Linked List | three names |
| 21 Merge Two Sorted Lists | dummy |
| 141 / 142 Linked List Cycle | tortoise and hare |
| 876 Middle, 19 Remove Nth From End | two fingers |
| 234 Palindrome, 143 Reorder List | middle + turn + compare/merge |
| 2 Add Two Numbers | dummy + carry |
| 138 Copy List with Random Pointer | dict old → new |
| 23 Merge k Sorted Lists | heap (chapter 54) |
| 25 Reverse Nodes in k-Group | turn piece by piece (hard) |
| 287 Find the Duplicate Number | the array *is* a chain with a circle! |
:::

::: can I can …
- [ ] turn a chain round without help and draw every step
- [ ] say what the dummy is good for
- [ ] find the middle and a circle
- [ ] say when a linked list is better than a list, and when it isn't
:::

::: quiz
Q: What does `head.next = before; after = head.next` do wrong?
A: The arrow is turned before the rest is remembered. `after` then points backwards, and the rest is lost.
Q: Why `slow is fast` and not `slow == fast`?
A: We want to know whether it's the same *node*, not whether they hold the same value (chapter 16).
Q: How long does it take to find item 500 in a chain?
A: 500 steps. In a list: one.
Q: Without a dummy, which case do people forget most often?
A: That the very first node is removed, so the head changes.
:::
