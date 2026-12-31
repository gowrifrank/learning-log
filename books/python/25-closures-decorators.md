# Closures and decorators: gift wrap for functions
> Give a function new powers without touching it.

::: story The second paper bag
A customer wants his biscuits as a present. Meera does not bake new biscuits. She takes the same biscuits, puts a ribbon around them and says: "Please."

The day after, somebody wants a present with a card. And somebody wants it weighed first. Each time the biscuits stay the same. Only the *wrapping* grows.

"That," writes Pixel, "is a decorator."
:::

## Step 1: a function that builds functions

```python
def make_adder(extra):
    def add(x):
        return x + extra          # extra comes from outside, and is remembered
    return add                    # no brackets: give back the machine itself

ginger = make_adder(3)
milk = make_adder(5)
print(ginger(12), milk(12), ginger.__closure__[0].cell_contents)
```
```out
15 17 3
```

`make_adder` has long finished, but its `extra` lives on in the backpack of the inner function. A function with a backpack is called a **closure**.

If the inner function wants to *change* something in the backpack, it says `nonlocal`:

```python
def make_counter():
    n = 0
    def click():
        nonlocal n
        n += 1
        return n
    return click
gate_a, gate_b = make_counter(), make_counter()
print(gate_a(), gate_a(), gate_a(), gate_b())
```
```out
1 2 3 1
```

::: warn The late look into the backpack
```python
wrong = [lambda: i for i in range(3)]
right = [lambda i=i: i for i in range(3)]
print([f() for f in wrong], [f() for f in right])
```
```out
[2, 2, 2] [0, 1, 2]
```
The lambda does not remember the *value* of `i`, but the *name*. When it runs, `i` is 2. The trick `i=i` takes a photo at once.
:::

## Step 2: wrap it

```python
import time
from functools import wraps

def timed(func):                                  # takes a function …
    @wraps(func)                                  # keep its name and its help text
    def wrapper(*args, **kwargs):                 # accept anything, pass it on
        start = time.perf_counter()
        result = func(*args, **kwargs)
        ms = (time.perf_counter() - start) * 1000
        print(f"{func.__name__}: {'fast' if ms < 500 else 'slow'}")
        return result                             # do not forget this one!
    return wrapper                                # … and gives back a wrapped one

@timed
def add_up(n):
    """Sum of the first n numbers."""
    return sum(range(n))

print(add_up(1000), "|", add_up.__name__, "|", add_up.__doc__)
```
```out
add_up: fast
499500 | add_up | Sum of the first n numbers.
```

::: key What the @ means
```py
@timed
def add_up(n): ...

# is exactly the same as
def add_up(n): ...
add_up = timed(add_up)
```
No magic. A function goes in, another one comes out and gets the old name.
:::

## Step 3: a decorator with settings

One more layer: a function that builds the decorator.

```python
def retry(times, on=Exception):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except on as e:
                    print(f"  attempt {attempt}: {e}")
            raise RuntimeError(f"{func.__name__} failed {times} times")
        return wrapper
    return decorator

calls = 0
@retry(times=3, on=ConnectionError)
def ask_server():
    global calls
    calls += 1
    if calls < 3:
        raise ConnectionError("no answer")
    return "train is on time"

print(ask_server())
```
```out
  attempt 1: no answer
  attempt 2: no answer
train is on time
```

Read it from outside to inside: *settings → function → call*. Three `def`, three jobs.

## The most useful one: a memory

```python
def remember(func):
    known = {}
    @wraps(func)
    def wrapper(*args):
        if args not in known:
            known[args] = func(*args)
        return known[args]
    return wrapper

steps = 0
@remember
def ways(n):                        # climb n stairs, 1 or 2 at a time
    global steps
    steps += 1
    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)

print(ways(60), "with", steps, "calls")
```
```out
2504730781961 with 61 calls
```

Without `@remember` it would be several *trillion* calls. Python has it ready: `functools.cache`, and `lru_cache(maxsize=1000)` with a limit. The arguments must be hashable (chapter 11), so tuples, not lists. Keep this in mind: it is half of dynamic programming.

## Where you meet decorators

| Decorator | What it does |
|---|---|
| `@property`, `@classmethod`, `@staticmethod` | chapters 21 and 22 |
| `@dataclass` | writes methods for you |
| `@functools.cache` | remembers answers |
| `@pytest.fixture`, `@pytest.mark.parametrize` | tests (chapter 27) |
| `@app.get("/menu")` | FastAPI: this function answers this web address |
| `@torch.no_grad()` | PyTorch: do not record for training |
| `@wp.kernel` | NVIDIA Warp: run this function on the graphics card |

The last three do not change the function so much as **register** it: "remember that this one exists, and what it is for".

```python
MENU = {}
def command(name):
    def decorator(func):
        MENU[name] = func
        return func                          # unchanged
    return decorator

@command("hi")
def greet(): return "Namaste!"
@command("price")
def price(): return "12"

print(sorted(MENU), MENU["hi"]())
```
```out
['hi', 'price'] Namaste!
```

## Order matters

```py
@timed        # second: around everything
@remember     # first: directly around the function
def f(x): ...
```

The one closest to the function wraps first. Read from bottom to top.

::: job In the interview
**"Write a decorator that measures time"** is one of the most common Python questions. You need: `*args, **kwargs`, `@wraps`, and `return result`. Then: "with an argument?" Three layers. Practise until it takes you two minutes.
:::

::: can I can…
- explain what a closure carries in its backpack
- write a timing decorator without looking
- say what @timed really means, without the @
- add a setting to a decorator
:::

::: quiz
Q: What does `return wrapper` hand back, and what would `return wrapper()` do?
A: The function itself. With brackets it would be called at once.
Q: What is @wraps(func) for?
A: The wrapped function keeps its name and help text.
Q: The decorated function suddenly returns None. What was forgotten?
A: `return result` in the wrapper.
Q: Why can @cache not be used with a list as argument?
A: The arguments are the key in a dictionary. A list is not hashable.
Q: @a above @b above def f. Which one wraps first?
A: b. The result is a(b(f)).
:::
