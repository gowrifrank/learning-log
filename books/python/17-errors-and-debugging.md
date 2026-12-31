# Errors and debugging: be a detective
> The program is never lying to you. It only answers a question that you did not ask.

::: story The missing forty rupees
At night there are forty rupees too few in the tin. Bittu wants to start again and count everything. Uncle Raju wants to blame the biscuit man.

Meera takes a notebook. "At noon the sum was right," she says. "At four it was right, too. At six it was wrong. So it happened between four and six. What happened between four and six?"

"The big school class," says Bittu slowly. "I gave change for 100 instead of 50. Almost."

A detective does not guess. She **halves** the time until the thief has no place left to hide.
:::

## Read the message

```py
def average(prices):
    return sum(prices) / len(prices)

print(average([]))
```
```out
Traceback (most recent call last):
  File "shop.py", line 4, in <module>
    print(average([]))
          ^^^^^^^^^^^
  File "shop.py", line 2, in average
    return sum(prices) / len(prices)
           ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

From the bottom up: **what** (division by zero), **where** (line 2, the `/`), **who called it** (line 4, with an empty list). The place where it *crashed* is line 2. The *cause* is line 4.

| Error | In plain words | Look at |
|---|---|---|
| `NameError` | I do not know this name | spelling, quotes, order of the lines |
| `TypeError` | wrong kind of thing | `print(type(x))`; often `None` from a missing return |
| `ValueError` | right kind, bad contents | `int("three")` |
| `IndexError` | past the end of the list | `range`, `i + 1` |
| `KeyError` | this key does not exist | `print(d.keys())` |
| `AttributeError` | this thing has no such method | often: it is `None` |
| `RecursionError` | a function calls itself for ever | the stop condition |

## try and except: a net under the rope

```python
def read_amount(text):
    try:
        amount = int(text)                  # only the risky line
    except ValueError:                      # only the error that I expect
        return f"{text!r} is not a number"
    else:                                   # when nothing went wrong
        return f"ok, {amount}"
    finally:                                # always, no matter what: clean up
        print("checked", repr(text), end=" -> ")

for t in ["3", "three", ""]:
    print(read_amount(t))
```
```out
checked '3' -> ok, 3
checked 'three' -> 'three' is not a number
checked '' -> '' is not a number
```

::: warn The net that hides the body
```py
try:
    everything()
except:              # catches ALL errors, even a misspelled name
    pass             # ...and tells nobody
```
This is the worst habit in Python. The program is wrong and silent. Catch only the error that you expect, and only around the line where you expect it.
:::

## raise: shout early

```python
def sell(glasses, stock):
    if glasses <= 0:
        raise ValueError(f"glasses must be positive, got {glasses}")
    if glasses > stock:
        raise ValueError(f"only {stock} left, you want {glasses}")
    return stock - glasses

for wish in (3, 0, 50):
    try:
        print("left:", sell(wish, 10))
    except ValueError as problem:
        print("refused:", problem)
```
```out
left: 7
refused: glasses must be positive, got 0
refused: only 10 left, you want 50
```

An error at the *place of the mistake* is a gift. Without the check, a stock of −40 would travel through the program and surprise somebody three files later.

You can give your own errors a name: `class OutOfChai(Exception): pass`, then `raise OutOfChai("come back tomorrow")`.

For things that "can never happen" there is `assert`:

```py
assert total >= 0, f"total is {total}?!"
```

It is a note to yourself while developing. Do not use it to check users: with `python -O` all asserts are switched off.

## The five steps of a detective

1. **Make it happen again.** Find the smallest input that shows the fault. `[]`, `[1]`, `[2, 2]`: small inputs are half the solution.
2. **Say what you expect and what you get.** Aloud. "I expect 3, I get 2."
3. **Halve.** Print in the middle. Is it still right there? Then the fault comes later. Else earlier.
4. **Change one thing**, only one. Run again.
5. **Keep the small input as a test** (chapter 27), so that this fault never comes back.

```python
def second_largest(a):
    best = second = 0
    for x in a:
        if x > best:
            second = best
            best = x
        print(f"  {x=} {best=} {second=}")          # the detective's notebook
    return second

print(second_largest([3, 9, 5]))
```
```out
  x=3 best=3 second=0
  x=9 best=9 second=3
  x=5 best=9 second=3
3
```

Expected 5, got 3. The notebook shows it: when `x=5` came, nothing happened. 5 is not larger than the best, but it *is* larger than the second. One case is missing: `elif x > second: second = x`. (And there is one more hidden fault. What happens with negative numbers?)

## The debugger: stop the time

A debugger halts the program in the middle and lets you look around.

- In VS Code: click left of a line number (a red dot), press **F5**. Then **F10** = next line, **F11** = into the function. On the left you see all values.
- Without VS Code: write `breakpoint()` into the program. Then type `n` (next), `s` (step into), `p x` (print x), `c` (continue), `q` (quit).

Learn it this week. It costs an hour and saves you a hundred.

::: tip Explain it to the duck
Put a rubber duck on the table and explain the program to it, line by line. Somewhere in the middle you will say "and here it adds… oh." It is really called *rubber duck debugging*, and it works because speaking is slower than reading.
:::

::: job In the interview
Interviewers *want* to see you debug. When your code fails, do not change things at random. Say: "I will walk through it with the input `[2, 2]`", and fill in a trace table. A calm search impresses more than a lucky first try.
:::

::: can I can…
- read a traceback from the bottom up
- catch exactly one kind of error
- find a fault by halving
- use the debugger to stop at a line
:::

::: quiz
Q: "TypeError: 'NoneType' object is not subscriptable". What happened, probably?
A: A function gave back None (missing return, or a.sort()), and then somebody wrote [ ] behind it.
Q: Why is a bare `except: pass` bad?
A: It hides every error, also those that you did not expect, for example a misspelled name.
Q: When does the else part of try run?
A: When no error happened in the try part.
Q: The result is wrong, and the program has 200 lines. What is your first step?
A: Find the smallest input that shows the fault, then print in the middle and halve.
:::
