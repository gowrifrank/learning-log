# Stacks: the pile of plates
> Last on top, first off again. Sounds too simple? Half of your computer runs on it.

::: story Washing up at the chai stall
Bittu washes plates and puts each clean one on top of the pile. Whoever needs one takes the top one. Nobody pulls out the third from the bottom.

"What a stupid order," says Bittu. "The plate at the bottom never gets a turn!" "For plates it's stupid," says Meera. "But for *going back* it's just right. Ctrl+Z undoes the **last** thing first."
:::

In Python a list is already a stack: `append` puts on top, `pop` takes from the top, `[-1]` looks at the top. All O(1).

```python
undo = []
for step in ["write 'chai'", "make bold", "delete line"]: undo.append(step)
print("top:", undo[-1]); print("undo:", undo.pop()); print("undo:", undo.pop()); print("left:", undo)
```
```out
top: delete line
undo: delete line
undo: make bold
left: ["write 'chai'"]
```

## Brackets that fit

`{[()]}` is fine, `([)]` isn't. The bracket that was opened **last** must be closed **first**. That's a stack.

```python
def fits(s):
    partner, stack = {")": "(", "]": "[", "}": "{"}, []
    for c in s:
        if c in "([{": stack.append(c)
        elif not stack or stack.pop() != partner[c]: return False
    return not stack                                   # nothing may stay open

print([fits(s) for s in ("{[()]}", "([)]", "((", "))", "")])
```
```out
[True, False, False, False, True]
```

Three ways to fail: the wrong one closes, one closes that was never opened, one stays open. Test all three!

## Brackets in brackets: unpacking

`3[a2[c]]` means: three times (a, then two times c) = `accaccacc`. When a bracket opens, put away what you have so far. When it closes, fetch it again.

```python
def unpack(s):
    stack, now, k = [], "", 0
    for c in s:
        if c.isdigit(): k = k * 10 + int(c)            # also 12[...]
        elif c == "[": stack.append((now, k)); now, k = "", 0
        elif c == "]": before, times = stack.pop(); now = before + now * times
        else: now += c
    return now

print(unpack("3[a2[c]]"), unpack("2[ab]x10[y]"))
```
```out
accaccacc ababxyyyyyyyyyy
```

This "put away, do the inner thing, fetch again" is exactly what Python itself does with function calls. The **call stack** in an error message is one of these piles (chapter 49).

## A calculator

Computers like to write sums differently: `3 4 + 2 *` instead of `(3 + 4) * 2`. No brackets necessary! Numbers go on the pile, a sign takes the top two.

```python
import operator

def rpn(text):
    do, stack = {"+": operator.add, "-": operator.sub, "*": operator.mul}, []
    for w in text.split():
        if w in do: b, a = stack.pop(), stack.pop(); stack.append(do[w](a, b))     # b comes out first!
        else: stack.append(int(w))
    return stack.pop()

print(rpn("3 4 + 2 *"), rpn("10 2 3 * -"))
```
```out
14 4
```

## The monotonic stack: who's the next taller one?

Now the most powerful kind. *For each day: how many days until it gets warmer?*

The simple way: from each day, look ahead. O(n²). The clever way: on the pile lie the days **that are still waiting for a warmer one**. If a warm day comes, it answers everyone on top who is colder.

```python
def wait_for_warmer(t):
    out, waiting = [0] * len(t), []                    # places; temperatures fall towards the top
    for i, x in enumerate(t):
        while waiting and t[waiting[-1]] < x:
            j = waiting.pop(); out[j] = i - j          # day j has found its answer
        waiting.append(i)
    return out

print(wait_for_warmer([33, 34, 35, 31, 29, 32, 36, 33]))
```
```out
[1, 1, 4, 2, 1, 1, 0, 0]
```

Step by step (what's waiting, as temperatures):

| New day | Gets an answer | Waiting afterwards |
|---|---|---|
| 33 | nobody | 33 |
| 34 | 33 | 34 |
| 35 | 34 | 35 |
| 31 | nobody | 35, 31 |
| 29 | nobody | 35, 31, 29 |
| 32 | 29 and 31 | 35, 32 |
| 36 | 32 and 35 | 36 |
| 33 | nobody | 36, 33 |

Each day goes on the pile once and off once. So **O(n)**, although there's a `while` in the `for`. The pile is always sorted: that's why it's called *monotonic*.

::: tip Which way round?
| I'm looking for … | The pile, from bottom to top | Pop when |
|---|---|---|
| next larger | falls | new > top |
| next smaller | rises | new < top |
| previous larger | falls | after popping, the top is the answer |
| previous smaller | rises | after popping, the top is the answer |
:::

## The king of stack problems: the largest rectangle

Bars of different heights stand side by side. What's the largest rectangle that fits in? For every bar we need: how far can I go left and right without meeting a **lower** one? Next smaller and previous smaller, both at once:

```python
def largest_rectangle(h):
    stack, best = [], 0
    for i, x in enumerate(h + [0]):                    # the 0 at the end clears the pile
        while stack and h[stack[-1]] >= x:
            height = h[stack.pop()]
            left = stack[-1] if stack else -1          # the previous smaller one
            best = max(best, height * (i - left - 1))
        stack.append(i)
    return best

print(largest_rectangle([2, 1, 5, 6, 2, 3]), largest_rectangle([4, 4, 4]))
```
```out
10 12
```

```bars
bar 0 | 2 |
bar 1 | 1 |
bar 2 | 5 | in the rectangle
bar 3 | 6 | in the rectangle: 2 wide × 5 high = 10
bar 4 | 2 |
bar 5 | 3 |
```

If a bar is popped, we know both its limits: the new one on the right (lower) and the one below it on the pile on the left (lower too). That's the whole proof.

## A stack that knows its smallest

*Build a stack with `push`, `pop`, `top` and `min`, all O(1).* When the smallest goes, who's next? Simply write down with every plate what the smallest was **up to here**:

```python
class MinStack:
    def __init__(self): self.a = []
    def push(self, x): self.a.append((x, min(x, self.a[-1][1]) if self.a else x))
    def pop(self): return self.a.pop()[0]
    def min(self): return self.a[-1][1]

s = MinStack()
for x in (5, 2, 7, 1): s.push(x)
print(s.min(), s.pop(), s.min(), s.pop(), s.min())
```
```out
1 1 2 7 2
```

::: job Problems for practice
| Problem | Idea |
|---|---|
| 20 Valid Parentheses | the classic |
| 155 Min Stack | write down the smallest with it |
| 150 Reverse Polish Notation | b comes out first |
| 394 Decode String | put away, fetch again |
| 71 Simplify Path | `..` pops |
| 739 Daily Temperatures, 496, 503 | next larger one |
| 84 Largest Rectangle in Histogram, 85 | next + previous smaller |
| 402 Remove K Digits | keep the pile rising |
| 735 Asteroid Collision | top against new |
| 227 Basic Calculator II | `*` at once, `+` later |
:::

::: can I can …
- [ ] name three things that work like a stack (undo, brackets, function calls)
- [ ] write the bracket check with all three errors
- [ ] explain what lies on the pile in "next warmer day"
- [ ] say why it's O(n)
:::

::: quiz
Q: What does `fits("(")` give, and which line is to blame?
A: False. The last one: `return not stack`. A bracket stayed open.
Q: In `rpn`, why is it `b, a = stack.pop(), stack.pop()`?
A: The second number lies on top and comes out first. With + it wouldn't matter, with − it would.
Q: What does `h + [0]` do in the rectangle problem?
A: A bar of height 0 at the end is lower than everyone: it pops all the bars that are still waiting. No extra loop.
Q: "For each house: the next lower one on the right." How does the pile lie?
A: Rising from bottom to top. If a lower one comes, it answers everyone on top who is higher.
:::
