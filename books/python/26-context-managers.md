# Context managers: always close the door
> What `with` really does, and how to build your own.

::: story The gas tap
Rule number one at the stall: whoever opens the gas closes the gas. In the evening, when the milk boils over, when a customer shouts, even when the stall is on fire: *especially* when the stall is on fire.

Last week Bittu was called away in the middle of everything. The gas stayed on.

"I need a tap," says Uncle Raju, "that closes by itself when somebody walks away."
:::

## The problem

Files, network connections, locks, database transactions, the memory of a graphics card: everything that you *borrow* must be given back, also when something goes wrong. The long way:

```python
f = open("a.txt", "w")
try:
    f.write("hello")
finally:                    # runs in any case
    f.close()
print(f.closed)
```
```out
True
```

The short way says the same:

```python
with open("a.txt") as f:
    text = f.read()
print(text, f.closed)
```
```out
hello True
```

## Two methods make the tap

```python
class Gas:
    def __enter__(self):
        print("gas on")
        return self                       # this comes out behind "as"
    def __exit__(self, kind, error, trace):
        print("gas off", f"(because of {kind.__name__})" if kind else "")
        return False                      # False: pass the error on

with Gas():
    print("  boil milk")

try:
    with Gas():
        raise RuntimeError("milk boils over")
except RuntimeError as e:
    print("caught outside:", e)
```
```out
gas on
  boil milk
gas off
gas on
gas off (because of RuntimeError)
caught outside: milk boils over
```

Even in the accident: gas off first, then the error travels on. If `__exit__` returns `True`, the error is swallowed. Do that rarely and on purpose.

## The shortcut: a generator with one yield

```python
from contextlib import contextmanager
import time

@contextmanager
def stopwatch(name):
    start = time.perf_counter()
    try:
        yield                                 # here the block under "with" runs
    finally:
        ms = (time.perf_counter() - start) * 1000
        print(f"{name}: {'under' if ms < 1000 else 'over'} one second")

with stopwatch("adding"):
    total = sum(range(100_000))
print(total)
```
```out
adding: under one second
4999950000
```

Before `yield`: open. After it: close. The `try … finally` is important, otherwise the closing is skipped when an error happens.

## Several at once

```python
from pathlib import Path
Path("in.txt").write_text("chai\nmilk\n")
with open("in.txt") as source, open("out.txt", "w") as target:
    for line in source:
        target.write(line.upper())
print(Path("out.txt").read_text().split())
```
```out
['CHAI', 'MILK']
```

Closing happens in reverse order: last opened, first closed. Like getting undressed.

## A pattern worth copying: change it for a moment

```python
import os
@contextmanager
def setting(name, value):
    old = os.environ.get(name)
    os.environ[name] = value
    try:
        yield
    finally:
        if old is None: del os.environ[name]
        else: os.environ[name] = old

with setting("MODE", "test"):
    print("inside:", os.environ["MODE"])
print("outside:", os.environ.get("MODE"))
```
```out
inside: test
outside: None
```

## You will meet these

| Written | Gives back |
|---|---|
| `with open(p) as f:` | the file |
| `with lock:` | the key to a shared room (chapter 32) |
| `with sqlite3.connect(p) as db:` | saves, or undoes everything after an error (it does **not** close the connection) |
| `with ThreadPoolExecutor() as pool:` | waits for all workers |
| `with torch.no_grad():` | switches recording on again |
| `with tempfile.TemporaryDirectory() as d:` | deletes the folder |
| `with pytest.raises(ValueError):` | a test that *wants* an error |
| `with contextlib.suppress(FileNotFoundError):` | ignores exactly this one |

There is also `async with`, for things that need to wait while opening and closing (chapter 32).

::: job In the interview
**"What happens in a with block when an exception is raised?"** `__exit__` is called with the type, the error and the traceback. It cleans up. If it returns something true, the error is swallowed, else it goes on. **C++ people** know the same idea as RAII: the destructor closes the door.
:::

::: can I can…
- explain why with is better than close() at the end
- write __enter__ and __exit__
- build a stopwatch with @contextmanager
:::

::: quiz
Q: Which two methods does an object need for `with`?
A: __enter__ and __exit__.
Q: What comes out behind `as`?
A: What __enter__ returns, or what the generator yields.
Q: Why try/finally around the yield?
A: So that the clean-up also runs when the block fails.
Q: `with sqlite3.connect(…) as db:` Is the connection closed afterwards?
A: No. It saves or undoes the changes. You must close it yourself.
:::
