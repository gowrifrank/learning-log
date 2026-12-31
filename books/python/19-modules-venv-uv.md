# Modules and packages: other people's tools
> Do not carve the wheel. Order it.

::: story The delivery
Uncle Raju does not grow tea. He does not keep a cow, and he does not make glasses. Each morning a van comes and brings everything, and he makes something new from it.

"In your world," Meera asks Pixel, "is there also a van?"

"A big one," writes Pixel. "Over six hundred thousand packages. And two rules: know what you order, and keep the kitchens apart."
:::

## import

A **module** is a file with Python code. A **package** is a folder of modules.

```python
import math                          # the whole toolbox, use it with its name
from random import Random            # one tool out of it
import datetime as dt                # with a shorter name

print(math.sqrt(144))
print(Random(7).randint(1, 6))
print((dt.date(2028, 3, 1) - dt.date(2028, 2, 1)).days, "days")      # a leap year
```
```out
12.0
3
29 days
```

`from math import *` tips the whole box onto the table. Then nobody knows which tool came from where. Do not do it.

## Your own module

Every file is already a module. Put this into `prices.py`:

```python
from pathlib import Path
Path("prices.py").write_text('''
MENU = {"chai": 12, "coffee": 20}

def total(order):
    return sum(MENU[name] * n for name, n in order.items())

if __name__ == "__main__":
    print("self test:", total({"chai": 2}))
''')
import sys; sys.path.insert(0, ".")          # only needed here, in the book's test program
import prices
print(prices.total({"chai": 2, "coffee": 1}), prices.__name__)
```
```out
44 prices
```

"self test" was **not** printed. Here is why:

::: key if __name__ == "__main__":
When you *start* a file, Python gives it the name `__main__`. When you *import* it, it gets its own name, here `prices`. So the block under this `if` runs only when the file is started directly. Put the start of your program there, and other files can borrow your functions in peace.
:::

::: warn Do not call your file random.py
or `math.py`, `test.py`, `json.py`, `numpy.py`. Python looks in your folder first, finds *your* file and is confused: *module 'random' has no attribute 'randint'*.
:::

## Separate kitchens: virtual environments

Project A needs NumPy 1, project B needs NumPy 2. In one common kitchen that ends in a fight. So each project gets its own: a **virtual environment**, a folder `.venv` with its own Python and its own packages.

With `uv` you hardly notice it:

```sh
uv init chai-shop          # a new project: folder, pyproject.toml, git
cd chai-shop
uv add requests rich       # fetch packages and write them into the list
uv run main.py             # run with exactly these packages
```

What `uv` keeps for you:

| File | What is in it | Into git? |
|---|---|---|
| `pyproject.toml` | what you *want*: "requests, version 2 or newer" | yes |
| `uv.lock` | what you *got*: every package with its exact version | yes |
| `.venv/` | the packages themselves | **no**, it can be rebuilt |

With these two small files anybody can build the same kitchen: `uv sync`.

The classic way, which you will still see everywhere:

```sh
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install requests
pip freeze > requirements.txt
```

For a single small script there is something nicer. Write the wish list into the file:

```py
# /// script
# dependencies = ["requests"]
# ///
import requests
print(requests.get("https://api.github.com").status_code)
```

`uv run script.py` reads the comment, builds the kitchen, runs the program.

## Who brings the van?

[PyPI](https://pypi.org) is the public store. Anybody may put something there. **Anybody.**

| Before you order | Why |
|---|---|
| check the spelling exactly | there are evil packages with names like `reqeusts` |
| look at the last release and the source code link | dead projects become a burden |
| ask: do I need it at all? | ten lines of your own are often better than a new dependency |
| keep the lock file in git | you get tomorrow what you tested today |

## The big names

| Job | Package |
|---|---|
| numbers, tables | NumPy, pandas, Polars |
| pictures and charts | Matplotlib, Pillow, OpenCV |
| machine learning | PyTorch, scikit-learn |
| web: fetch, serve | httpx, requests; FastAPI |
| tests, checks | pytest, ruff, pyright |
| data with rules | pydantic |

::: fun Lazy imports
Big packages take a second or more to load. Since Python 3.15 you may write `lazy import torch`: it is loaded only when it is first used ([PEP 810](https://peps.python.org/pep-0810/)). Handy for command line tools that should answer at once.
:::

::: job In the interview
**"It works on my machine. What do you do?"** Lock file with exact versions, one environment per project, the same Python version, and a container (Docker) when system libraries matter too. Say *reproducible*.
:::

::: can I can…
- import a whole module, one tool, and with a short name
- write my own module and explain `__main__`
- start a project with uv and add a package
- say which files belong in git and which do not
:::

::: quiz
Q: Why does each project get its own environment?
A: Projects need different versions. In one common place they would break each other.
Q: What is the job of uv.lock?
A: It writes down the exact versions, so that everybody gets the same packages.
Q: When does the block under `if __name__ == "__main__":` run?
A: Only when the file is started directly, not when it is imported.
Q: Your file is called random.py and `random.randint` does not work. Why?
A: Python imports your own file instead of the real module. Rename it (and delete __pycache__).
:::
