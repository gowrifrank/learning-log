# Tests: a safety net you knit yourself
> How to change a program without fear.

::: story The tasting spoon
Before the first glass is sold, Uncle Raju takes a small spoon and tastes. Every morning, for thirty years.

"But it is the same recipe!" says Bittu.

"The same recipe, yes. And other milk, other sugar, another gas bottle. And another Bittu."

It takes three seconds. It has saved him from salted chai twice.
:::

## The first test

A test is a small function that calls your function and says what must come out.

```python
from pathlib import Path
Path("shop.py").write_text('''
def bill(glasses, price=12):
    """Every tenth glass is free."""
    if glasses < 0:
        raise ValueError("glasses must not be negative")
    return (glasses - glasses // 10) * price
''')
import sys; sys.path.insert(0, ".")
from shop import bill

def test_normal():
    assert bill(2) == 24

def test_tenth_is_free():
    assert bill(9) == 9 * 12
    assert bill(10) == 9 * 12
    assert bill(20) == 18 * 12

for t in (test_normal, test_tenth_is_free):
    t(); print(t.__name__, "ok")
```
```out
test_normal ok
test_tenth_is_free ok
```

In real life you do not write the loop at the end. You put the tests in `tests/test_shop.py` and let **pytest** find them:

```sh
uv add --dev pytest
uv run pytest             # all tests
uv run pytest -k tenth    # only those with "tenth" in the name
uv run pytest -x --pdb    # stop at the first failure and open the debugger there
```

When something fails, pytest shows both sides:

```py
>       assert bill(10) == 10 * 12
E       assert 108 == 120
E        +  where 108 = bill(10)
```

## What to test: the edges

Faults do not live in the middle of the room. They live in the corners.

| Always try | For a function with a list |
|---|---|
| nothing | `[]` |
| one | `[5]` |
| two, equal | `[2, 2]` |
| the border and one step to each side | 9, 10, 11 glasses |
| negative, zero | `-1`, `0` |
| already sorted, sorted backwards | `[1, 2, 3]`, `[3, 2, 1]` |
| very large | 100,000 pieces: is it fast enough? |
| forbidden | does the right error come? |

## Many cases, one test

```py
import pytest

@pytest.mark.parametrize("glasses, expected", [
    (0, 0), (1, 12), (9, 108), (10, 108), (11, 120),
])
def test_bill(glasses, expected):
    assert bill(glasses) == expected

def test_refuses_negative():
    with pytest.raises(ValueError, match="negative"):
        bill(-1)
```

Five lines of a table, five separate tests. When a new fault shows up, you add one line.

## Fixtures: lay the table before each test

```py
@pytest.fixture
def full_tin():
    tin = Tin()
    tin.put(100)
    yield tin              # the test runs here
    tin.close()            # clean up afterwards

def test_take(full_tin):   # pytest sees the name and hands it over
    full_tin.take(30)
    assert full_tin.total == 70

def test_saves(tmp_path):  # ready-made: an empty folder only for this test
    save(tmp_path / "book.json", {"a": 1})
    assert load(tmp_path / "book.json") == {"a": 1}
```

Each test gets a **fresh** tin. Tests must not depend on each other or on their order.

## How to test the clock, chance and the internet?

You cannot expect that "now" is always the same. So do not hide it inside. **Hand it in:**

```python
def greeting(hour):                       # pure: easy to test
    return "Good morning" if hour < 12 else "Good evening"

def roll(rng):                            # chance is handed in
    return rng.randint(1, 6)

import random
assert greeting(9) == "Good morning"
assert roll(random.Random(3)) == roll(random.Random(3))       # same seed, same roll
print("both ok")
```
```out
both ok
```

If you cannot change the code, `monkeypatch` or `unittest.mock` can put a puppet in the place of the real thing. But every puppet is a sign: this function does too much at once.

## The strongest weapon: compare with the slow truth

You have a clever, fast solution, and next to it a stupid, slow one that is surely right. Let chance invent a thousand inputs:

```python
def fast(a):                              # largest sum of neighbours (chapter 65)
    best = here = a[0]
    for x in a[1:]:
        here = max(x, here + x)
        best = max(best, here)
    return best

def slow(a):                              # try all pieces: slow, but obviously right
    n = len(a)
    return max(sum(a[i:j]) for i in range(n) for j in range(i + 1, n + 1))

rng = random.Random(0)
for _ in range(1000):
    a = [rng.randint(-5, 5) for _ in range(rng.randint(1, 8))]
    assert fast(a) == slow(a), a          # on failure it shows the input
print("1000 random tests ok")
```
```out
1000 random tests ok
```

Use **small** numbers and **short** lists: then the corners appear by themselves, and the failing example is easy to read. This trick will save you again and again in the DSA part. The library `hypothesis` does it professionally and even shrinks the failing example for you.

## Kinds of tests

```layers
A few big ones | the whole program, as a user would use it: slow, but real
Some in the middle | several parts together: database, files
Many small ones | one function, a few milliseconds: run them all the time
```

::: tip First the test, then the repair
A fault was found? First write a test that shows it (red). Then repair (green). Now it can never come back unnoticed. Some people work like this always, also with new code: *test-driven development*.
:::

::: warn 100 % coverage is not 100 % right
`pytest --cov` shows which lines the tests have touched. Touched does not mean checked: a test without `assert` touches everything and proves nothing.
:::

::: job In the interview
After the solution, do not wait for the question. Say: "I would test it with an empty list, one element, two equal ones and a very large input", and go through one of them by hand. Many candidates forget it. Interviewers write it down.
:::

::: can I can…
- write a test function with assert
- list five edge cases for any list function
- test that an error is raised
- compare a fast solution with a slow one on random inputs
:::

::: quiz
Q: What must a file and its functions be called so that pytest finds them?
A: test_….py, and the functions test_…
Q: A function uses datetime.now() inside. How do you make it testable?
A: Hand the time in as an argument.
Q: Why short lists with small numbers in random tests?
A: The special cases (equal, empty, negative) appear often, and the failing example is readable.
Q: You found a fault. What is the first thing you write?
A: A test that fails because of it.
:::
