# Backtracking: try it, and take it back
> Walk into the maze. Dead end? One step back, next door.

::: story The maze at the fair
Bittu stands in a maze of mirrors. His rule: at every fork he takes the leftmost door he hasn't tried yet and puts a chalk mark on it. If he hits a wall, he walks **back to the last fork** and takes the next door.

"That can take a while," says Meera. "But you're sure to find the exit. And you never need to remember more than the way you're standing on right now."
:::

Backtracking means: **choose · explore · un-choose.** It's a walk through a tree of decisions that nobody has built. The tree only exists because the function calls itself.

```py
def go(state):
    if finished(state):
        results.append(copy_of(state))
        return
    for choice in choices(state):
        if not allowed(choice, state): continue     # cut off the branch early
        do(choice, state)                           # choose
        go(state)                                   # explore
        undo(choice, state)                         # un-choose
```

Learn this frame by heart. Almost every problem of this chapter is this frame with two or three words changed.

## All subsets: with or without you

*Three toppings: ginger, cardamom, mint. Which chais are possible?* For every topping there are two answers: yes or no. So 2 · 2 · 2 = 8.

```python
def subsets(items):
    out, now = [], []
    def go(i):
        if i == len(items): out.append(now[:]); return
        go(i + 1)                                    # without item i
        now.append(items[i]); go(i + 1); now.pop()   # with item i, then take it back
    go(0)
    return out

for s in subsets(["ginger", "mint", "cardamom"]): print(s)
```
```out
[]
['cardamom']
['mint']
['mint', 'cardamom']
['ginger']
['ginger', 'cardamom']
['ginger', 'mint']
['ginger', 'mint', 'cardamom']
```

::: warn The most common mistake of all
`out.append(now)` instead of `out.append(now[:])`. There's only **one** list `now`, and in the end it's empty. Then you've stored eight times the same empty list (chapter 10: names are labels, not boxes). The `[:]` makes a photo.
:::

## All orders

*In which orders can three people stand in the queue?* At each place: everyone who isn't standing yet.

```python
def orders(items):
    out, now, used = [], [], [False] * len(items)
    def go():
        if len(now) == len(items): out.append("".join(now)); return
        for i, x in enumerate(items):
            if used[i]: continue
            used[i] = True; now.append(x)
            go()
            now.pop(); used[i] = False
    go()
    return out

print(orders("ABC"))
```
```out
['ABC', 'ACB', 'BAC', 'BCA', 'CAB', 'CBA']
```

## Combinations: only look forward

*Which coins give exactly 7? Each coin may be used as often as you like.* [2, 3, 5]. So that 2+5 and 5+2 aren't both counted, there's a rule: **only take coins from the current place onwards, never look back.**

```python
def pay(coins, goal):
    out, now = [], []
    def go(start, rest):
        if rest == 0: out.append(now[:]); return
        for i in range(start, len(coins)):
            if coins[i] > rest: break                # sorted: all the others are too large as well
            now.append(coins[i]); go(i, rest - coins[i]); now.pop()    # i, not i + 1: again allowed
    coins.sort(); go(0, goal)
    return out

print(pay([2, 3, 5], 7), pay([2, 3, 5], 10))
```
```out
[[2, 2, 3], [2, 5]] [[2, 2, 2, 2, 2], [2, 2, 3, 3], [2, 3, 5], [5, 5]]
```

Three small switches make almost all variants:

| The problem says | Then |
|---|---|
| each one as often as you like | `go(i, …)` |
| each one only once | `go(i + 1, …)` |
| the list contains equal ones, but no result twice | sort, and `if i > start and a[i] == a[i-1]: continue` |
| the order counts | no `start`, but `used` |

## The queens

*Place 8 queens on a chessboard so that none attacks another.* The most famous backtracking problem. One queen per row, so we only have to pick columns. Two queens attack each other if they stand in the same column, or if they are as many columns apart as rows (then they share a diagonal).

```python
def queens(n):
    out, cols = [], []
    def go(r):
        if r == n: out.append(cols[:]); return
        for c in range(n):
            if all(c != k and abs(c - k) != r - i for i, k in enumerate(cols)):
                cols.append(c); go(r + 1); cols.pop()
    go(0)
    return out

print([len(queens(n)) for n in range(1, 9)])
for c in queens(6)[0]: print(". " * c + "Q " + ". " * (5 - c))
```
```out
[1, 0, 0, 2, 10, 4, 40, 92]
. Q . . . .
. . . Q . .
. . . . . Q
Q . . . . .
. . Q . . .
. . . . Q .
```

Here you can see the power of cutting off early. Eight queens on 64 fields without thinking: 4,426,165,368 possibilities. One per row: 8⁸ = 16,777,216. With "stop as soon as two attack each other": 

```python
def count_visits(n):
    visits = 0
    def go(r, cols):
        nonlocal visits; visits += 1
        if r < n:
            for c in range(n):
                if all(c != k and abs(c - k) != r - i for i, k in enumerate(cols)): go(r + 1, cols + [c])
    go(0, [])
    return visits

print(count_visits(8))
```
```out
2057
```

Cutting off dead branches is called **pruning**, like in the garden. The earlier you cut, the more you save.

## Sudoku

Fill the first empty field with a digit that's allowed. Go on. Stuck? Go back, next digit. Better: always take the field with the **fewest** possibilities first, then the tree stays thin.

```python
def solve(b):
    best = None
    for r in range(9):
        for c in range(9):
            if b[r][c] == ".":
                box = {b[r // 3 * 3 + i][c // 3 * 3 + j] for i in range(3) for j in range(3)}
                can = set("123456789") - set(b[r]) - {b[i][c] for i in range(9)} - box
                if best is None or len(can) < len(best[2]): best = (r, c, can)
    if best is None: return True                      # nothing empty any more: solved
    r, c, can = best
    for d in sorted(can):
        b[r][c] = d
        if solve(b): return True                      # one solution is enough: straight out
    b[r][c] = "."
    return False

board = [list(x) for x in """53..7....
6..195...
.98....6.
8...6...3
4..8.3..1
7...2...6
.6....28.
...419..5
....8..79""".split()]
print(solve(board)); print("\n".join("".join(r) for r in board[:3]))
```
```out
True
534678912
672195348
198342567
```

## How slow is it?

| Problem | Leaves of the tree | n = 10 | n = 20 |
|---|---|---|---|
| subsets | 2ⁿ | 1,024 | 1,048,576 |
| orders | n! | 3,628,800 | 2.4 · 10¹⁸ |

So look at the limits (chapter 39): **n ≤ 10** smells of orders, **n ≤ 20** of subsets, **n ≤ 9** of a board. If n is larger, there's a better idea than trying everything: often dynamic programming (chapter 65), if the same half-finished state comes up again and again.

::: tip Python has it ready-made
`itertools.permutations`, `combinations`, `product` (chapter 20). In real programs, use them. In the interview you have to be able to write them yourself, and you can only cut off branches early in your own version.
:::

::: job In the interview
Key words: **"all possible …"**, **"find every …"**, **"is there a way to …"** with small n.

| Problem | What's special |
|---|---|
| 78 / 90 Subsets I, II | with or without; equal ones |
| 46 / 47 Permutations I, II | `used` |
| 39 / 40 Combination Sum I, II | `i` or `i + 1` |
| 77 Combinations | cut off when too few are left |
| 17 Letter Combinations of a Phone Number | one digit per level |
| 22 Generate Parentheses | open ≤ n, closed ≤ open |
| 79 Word Search | mark the field, put it back |
| 131 Palindrome Partitioning | where do I cut next? |
| 51 / 52 N-Queens | faster with three sets: column, `r − c`, `r + c` |
| 37 Sudoku Solver | the field with the fewest possibilities first |
| 93 Restore IP Addresses | three dots |
:::

```python
def brackets(n):
    out = []
    def go(s, open_, closed):
        if len(s) == 2 * n: out.append(s); return
        if open_ < n: go(s + "(", open_ + 1, closed)
        if closed < open_: go(s + ")", open_, closed + 1)
    go("", 0, 0)
    return out

print(brackets(3))
```
```out
['((()))', '(()())', '(())()', '()(())', '()()()']
```

(With texts you don't need to take anything back: `s + "("` is a **new** text, the old one stays as it was.)

::: can I can …
- [ ] write the frame "choose, explore, un-choose" by heart
- [ ] draw the decision tree for three items
- [ ] explain why `now[:]` and not `now`
- [ ] say when `i`, when `i + 1` and when `used`
- [ ] estimate from n whether trying everything is possible
:::

::: quiz
Q: Bittu's program prints `[[], [], [], []]` instead of the four subsets. What did he forget?
A: The copy. He stored the same list four times, and in the end it's empty. `out.append(now[:])`.
Q: How many subsets does a list with 5 elements have? And how many orders?
A: 2⁵ = 32 subsets, 5! = 120 orders.
Q: What's pruning?
A: Not entering a branch as soon as it's certain that no solution can be found there.
Q: Why does the sudoku solver take the field with the fewest possibilities first?
A: Few possibilities = few branches right at the top of the tree. With exactly one possibility there's no guessing at all.
:::
