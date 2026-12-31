# Loops: do it again
> The computer's real superpower is that it never gets bored.

::: story A thousand glasses
Before a festival, uncle Raju must stamp a thousand paper cups: *Raju Chai*. Bittu starts. After cup 60 he sighs, after cup 90 he smears, after cup 130 he falls asleep.

"How many lines do I need for a thousand cups?" Meera asks Pixel.

"Two."
:::

```python
for cup in range(3):                  # with 1000 it is the same two lines
    print("stamp cup number", cup)
```
```out
stamp cup number 0
stamp cup number 1
stamp cup number 2
```

## for: once for each thing

*Read it aloud:* "for each cup in 0, 1, 2: do the block." After each round the label `cup` moves to the next value.

You can walk through anything that holds several things:

```python
for letter in "TEA":
    print(letter, end=" ")
print()
for drink in ["chai", "coffee", "milk"]:
    print("We have", drink)
```
```out
T E A
We have chai
We have coffee
We have milk
```

## range: numbers on demand

| Write | Gives | Say |
|---|---|---|
| `range(5)` | 0 1 2 3 4 | five numbers, from 0 |
| `range(2, 6)` | 2 3 4 5 | from 2 up to, not including, 6 |
| `range(0, 10, 3)` | 0 3 6 9 | in steps of 3 |
| `range(5, 0, -1)` | 5 4 3 2 1 | backwards |

The end is not included, just like when you cut strings. So `range(len(word))` gives exactly the valid positions.

When you need the position **and** the value, do not count by hand:

```python
for place, name in enumerate(["Asha", "Bilal", "Chen"], start=1):
    print(place, name)
for name, tea in zip(["Asha", "Bilal"], ["ginger", "masala"]):      # two lists side by side
    print(name, "drinks", tea)
```
```out
1 Asha
2 Bilal
3 Chen
Asha drinks ginger
Bilal drinks masala
```

## while: until something happens

`for` is for "I know the things". `while` is for "I do not know how often":

```python
water, minutes = 24.0, 0
while water < 100:                     # as long as this is true
    water += 9.5
    minutes += 1
print(f"boiling after {minutes} minutes at {water:.1f} degrees")
```
```out
boiling after 8 minutes at 100.0 degrees
```

A `while` needs three things: a **start**, a **question**, and a **step** that will make the question false one day. Forget the step and it runs for ever. (Stop it with **Ctrl + C**.)

| Use `for` | Use `while` |
|---|---|
| each item of a list, each letter, n times | until the answer is right, until the number is 0, until the file ends |

## break and continue

- `break`: leave the loop now.
- `continue`: skip the rest of this round, go to the next.

```python
queue = ["Asha", "", "Bilal", "INSPECTOR", "Chen"]
for person in queue:
    if person == "":
        continue                       # an empty place in the queue: next!
    if person == "INSPECTOR":
        print("Everybody smile!")
        break                          # stop serving
    print("chai for", person)
```
```out
chai for Asha
chai for Bilal
Everybody smile!
```

## The five patterns

Nine out of ten beginner loops are one of these. Learn them like dance steps. Each has the same shape: **something before the loop, a small change inside, the answer after it.**

```python
sales = [12, 40, 7, 40, 25]

total = 0                              # 1. ACCUMULATE: add up
for s in sales:
    total += s

count = 0                              # 2. COUNT: how many fit?
for s in sales:
    if s > 20:
        count += 1

best = sales[0]                        # 3. BEST SO FAR: remember the champion
for s in sales:
    if s > best:
        best = s

found = False                          # 4. FLAG: does one exist?
for s in sales:
    if s == 7:
        found = True
        break

big = []                               # 5. COLLECT: keep the ones that fit
for s in sales:
    if s > 20:
        big.append(s)

print(total, count, best, found, big)
```
```out
124 3 40 True [40, 40, 25]
```

Python has a ready tool for each (`sum`, `max`, `in`, …). Write them by hand anyway, ten times. Hard problems are these five patterns in disguise.

::: warn Best so far: where do you start?
`best = 0` is wrong when all numbers are negative: the answer would be 0, which is not even in the list. Start with the first item, or with `float("-inf")`.
:::

## Taking a number apart

A while-loop classic, with your friends `%` and `//`:

```python
n, digits_sum = 4729, 0
while n > 0:
    digit = n % 10          # look at the last digit
    digits_sum += digit
    n //= 10                # cut it off
    print(f"{digit=} {digits_sum=} {n=}")
```
```out
digit=9 digits_sum=9 n=472
digit=2 digits_sum=11 n=47
digit=7 digits_sum=18 n=4
digit=4 digits_sum=22 n=0
```

::: job In the interview
**"What does the `else` after a loop do?"** It runs only when the loop ended *without* `break`. Handy for searching: `for x in items: if ok(x): break` / `else: print("nothing found")`. Many Python programmers do not know it, so explain it in a comment when you use it.
:::

::: try Guess my number
Pixel thinks of a number (`import random; secret = random.randint(1, 100)`). Ask the player again and again, answer "higher" or "lower", count the tries. Then find the best strategy. (You just discovered binary search, chapter 51.)
:::

::: can I can…
- choose between for and while
- write `range` for 10, 8, 6, 4, 2
- write the five patterns without looking
- stop a program that runs for ever
:::

::: quiz
Q: How many times does `for i in range(3, 9, 2)` run, and with which values?
A: Three times: 3, 5, 7.
Q: What are the three things that a while loop needs?
A: A start, a question, and a step that changes something in the question.
Q: What is the difference between break and continue?
A: break leaves the loop completely, continue jumps to the next round.
Q: total = 0 stands INSIDE the loop by mistake. What happens?
A: It is set back to 0 in each round. In the end total holds only the last item.
Q: Why not start "best so far" with 0?
A: If all values are below 0, the answer would be 0, which is wrong.
:::
