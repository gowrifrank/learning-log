# Clean code, logging and your own commands
> Code is read ten times more often than it is written.

::: story The recipe of the substitute
Uncle Raju is ill. A cousin takes over, and finds the recipe on the wall: *"m. 2, b., g. (not much!), s. as always."*

"As always?" the cousin despairs.

That evening Meera writes a new one. *"For 10 glasses: 1 litre of water, 30 g of tea, boil 3 minutes…"* It is not shorter. But anybody can cook from it, even a tired cousin at five in the morning.

The most important reader of your code is a tired person. Usually it is you.
:::

## Before and after

```py
def calc(l, f):
    r = []
    for i in range(len(l)):
        if l[i][1] > 0:
            if f == True:
                r.append(l[i][0].upper())
            else:
                r.append(l[i][0])
    return r
```

```python
def names_with_debt(customers, *, shout=False):
    """Names of everybody who still owes something."""
    names = [name for name, owes in customers if owes > 0]
    return [n.upper() for n in names] if shout else names

print(names_with_debt([("Asha", 12), ("Chen", 0)], shout=True))
```
```out
['ASHA']
```

## Eight habits

| Habit | Why |
|---|---|
| **Names say what it is**: `waiting_minutes`, not `wm` or `data2` | no comment needed |
| **A function does one thing**; if you need "and" to describe it, cut it | easy to test |
| **Leave early** (guard clauses) instead of five levels of `if` | flat code is easy to read |
| **No magic numbers**: `FREE_EVERY = 10` | one place to change |
| **Do not repeat yourself**, from the third time on | twice may be chance |
| **A comment says why**, the code says what | *"the scale needs 2 s to settle"* |
| **Delete dead code** | git remembers it |
| **Follow the common style** (PEP 8) and let a tool do it | no more fighting about spaces |

Leaving early, in practice:

```python
def serve(customer, stock):
    if not customer:
        return "nobody there"
    if stock == 0:
        return "sold out"
    return f"chai for {customer}"          # the normal case stands free at the end
print(serve("Asha", 3), "|", serve("Asha", 0))
```
```out
chai for Asha | sold out
```

Let the machines do the boring part:

```sh
uv run ruff format .        # makes the layout uniform
uv run ruff check --fix .   # finds typical faults
```

## Logging: the ship's diary

`print` is fine for playing. A program that runs alone at night needs a diary, with time and importance:

```python
import logging, sys
logging.basicConfig(level=logging.INFO, stream=sys.stdout,
                    format="%(levelname)-7s %(name)s: %(message)s")
log = logging.getLogger("stall")

log.debug("sugar spoon number 3")                     # too detailed: not shown now
log.info("sold %d glasses", 3)
log.warning("only %d g of tea left", 120)
try:
    1 / 0
except ZeroDivisionError:
    log.error("could not calculate the average")
```
```out
INFO    stall: sold 3 glasses
WARNING stall: only 120 g of tea left
ERROR   stall: could not calculate the average
```

| Level | For |
|---|---|
| DEBUG | details while searching for a fault |
| INFO | normal life: started, saved, finished |
| WARNING | strange, but it goes on |
| ERROR | something did not work |
| CRITICAL | the whole program must stop |

Change **one** line (`level=DEBUG`) and you see more, without deleting or adding a single print. In real programs add `%(asctime)s` to the format. Inside an `except`, `log.exception("…")` also writes the whole traceback.

## Your program as a command

```python
import argparse

def build_parser():
    p = argparse.ArgumentParser(description="The credit book of the stall")
    p.add_argument("name", help="who pays or buys")
    p.add_argument("amount", type=int, help="in rupees")
    p.add_argument("--pay", action="store_true", help="paying back instead of buying")
    p.add_argument("-n", "--note", default="", help="a short note")
    return p

args = build_parser().parse_args(["Asha", "24", "--pay"])     # normally: parse_args()
print(args.name, args.amount, args.pay)
```
```out
Asha 24 True
```

On the command line it looks like this, and the help comes for free:

```sh
python book.py Asha 24 --pay
python book.py --help
```

## The skeleton of a good script

```py
"""What this program does, in one sentence."""
import argparse
import logging

log = logging.getLogger(__name__)
FREE_EVERY = 10

def work(path: str) -> int:
    ...

def main() -> int:
    args = build_parser().parse_args()
    logging.basicConfig(level=logging.INFO)
    work(args.path)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

Copy it, keep it. The number that a program returns to the system means: 0 = all well, everything else = trouble. Other programs rely on it.

## Settings and secrets

::: warn Never in the code
Passwords and API keys do not belong in the program, and never into git. Bots search public code for them, and find them within minutes. Put them into environment variables: `os.environ["SHOP_KEY"]`, or into a file `.env` that is listed in `.gitignore`. Has one slipped in? Deleting is not enough, git remembers. Make the key invalid and get a new one.
:::

::: job In the interview
Good names are the cheapest points in the whole interview. `left`, `right`, `seen`, `best` instead of `a`, `b`, `c`. And tell why you cut something into a helper function: "This part deserves a name."
:::

::: can I can…
- turn nested ifs into early returns
- choose the right log level
- give my program arguments and a help text
- say where a password belongs
:::

::: quiz
Q: What should a comment explain?
A: Why something is done. The code itself shows what is done.
Q: What is the advantage of logging over print?
A: Levels, time and place, switched in one line, also into a file.
Q: What does the return code 0 mean?
A: Everything went well.
Q: You pushed an API key to GitHub and deleted it a minute later. Finished?
A: No. It is in the history and maybe already found. Make the key invalid.
:::
