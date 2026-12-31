# Sharing your code: packages, git and robots that check
> Code that only runs on your computer is a diary. Code that runs everywhere is a tool.

::: story "It works at my place"
Meera's bill program is so good that uncle Raju's friend wants it for his stall on platform 4. Meera copies the file onto a USB stick. Platform 4 calls: "It says *ModuleNotFoundError*." Then: "Which Python do I need?" Then: "Bittu changed a line, now nothing works. Can you bring the old one?"

Three calls, three missing things: a **package** (all in one box, with a list of what it needs), a **history** (every old version can come back) and a **watchman** who tries everything before it goes out.
:::

## The project folder

One command builds the usual shape:

```sh
uv init --lib chaibook
```

```layers
pyproject.toml | the label on the box: name, version, what it needs
src/chaibook/__init__.py | your code
tests/test_bill.py | your tests
README.md | what is it, how do I start it, one example
.gitignore | what must not go into the history
uv.lock | the exact version of every helper package
```

The label is a small text file in the TOML format:

```sh
[project]
name = "chaibook"
version = "0.1.0"
description = "Bills for a chai stall"
readme = "README.md"
requires-python = ">=3.12"
dependencies = []

[build-system]
requires = ["uv_build>=0.13.5,<0.14.0"]
build-backend = "uv_build"

[dependency-groups]
dev = ["pytest>=9.2.0", "ruff>=0.17.8"]
```

| Part | Who needs it |
|---|---|
| `dependencies` | everybody who uses your package |
| `dependency-groups` | only people who work *on* it |
| `build-system` | the tool that packs the box |

::: key Two files, two promises
`pyproject.toml` says what is **allowed** ("NumPy 2 or newer"). `uv.lock` says what is **exactly** installed ("NumPy 2.6.0, with this fingerprint"). Both go into git. With the lock file, `uv sync` builds the same workshop on every computer.
:::

## Pack the box

```sh
uv build
```
```out
Successfully built dist/chaibook-0.1.0.tar.gz
Successfully built dist/chaibook-0.1.0-py3-none-any.whl
```

The `.whl` file is a **wheel**: a zip file with your code and a label. Read its name aloud:

| Piece | Meaning |
|---|---|
| `chaibook-0.1.0` | name and version |
| `py3` | any Python 3 |
| `none` | needs no special Python interface for C code |
| `any` | runs on any computer |

A package with C++ inside is called something like `…-cp313-cp313-manylinux_2_28_x86_64.whl`: only Python 3.13, only Linux, only Intel or AMD. That's why such packages come in ten or more wheels.

`uv publish` puts the box on PyPI, the public shop. Then the whole world can write `uv add chaibook`. Names there are taken forever, so practise on the test shop `test.pypi.org` first.

### What do the three numbers say?

```python
def what_changed(old, new):
    """Semantic versioning: MAJOR.MINOR.PATCH"""
    a, b = [tuple(map(int, v.split("."))) for v in (old, new)]
    if b[0] > a[0]: return "careful: old code may break"
    if b[1] > a[1]: return "something new, old code still works"
    return "only a repair"

print(what_changed("1.4.2", "1.4.3"))
print(what_changed("1.4.3", "1.5.0"))
print(what_changed("1.5.0", "2.0.0"))
print("1.10.0" > "1.9.0", (1, 10, 0) > (1, 9, 0))
```
```out
only a repair
something new, old code still works
careful: old code may break
False True
```

Look at the last line. As text, 1.10 comes *before* 1.9, because the character `1` comes before `9`. As tuples of numbers it's right. A favourite small interview question.

## Git: a history with save points

Git takes a photo of the whole folder whenever you say so. Such a photo is a **commit**.

```flow
Working folder | you change files
Stage | git add: "this goes into the photo"
Commit | git commit: click, with a sentence why
Remote | git push: a copy on GitHub
```

The ten commands for 95 % of all days:

| I want to … | Command |
|---|---|
| start | `git init` or `git clone <address>` |
| see what is going on | `git status`, `git diff` |
| take a photo | `git add bill.py`, then `git commit -m "Fix rounding of cents"` |
| see the album | `git log --oneline` |
| try something on the side | `git switch -c new-menu` |
| go back to the main road | `git switch main` |
| bring the side road in | `git merge new-menu` |
| get and send | `git pull`, `git push` |
| throw away a change I have not saved | `git restore bill.py` |
| undo an old commit with a new one | `git revert <number>` |

A commit points to the one before it. A **branch** is nothing but a sticky note with a name on one commit. So the whole history is a graph, and in part 6 you'll learn to walk through graphs:

```svg
<svg viewBox="0 0 640 170" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="14">
<g stroke="#76b900" stroke-width="3" fill="none"><path d="M60 110H580"/><path d="M200 110C240 110 240 45 290 45H390C440 45 440 110 480 110" stroke="#4aa3ff"/></g>
<g fill="#76b900"><circle cx="60" cy="110" r="12"/><circle cx="200" cy="110" r="12"/><circle cx="340" cy="110" r="12"/><circle cx="480" cy="110" r="12"/><circle cx="580" cy="110" r="12"/></g>
<g fill="#4aa3ff"><circle cx="290" cy="45" r="12"/><circle cx="390" cy="45" r="12"/></g>
<g fill="currentColor" text-anchor="middle"><text x="60" y="145">start</text><text x="200" y="145">prices</text><text x="340" y="145">fix</text><text x="480" y="145">merge</text><text x="580" y="145">main</text><text x="290" y="24">menu</text><text x="390" y="24">new-menu</text></g>
</svg>
```

::: warn Never into git
Passwords, API keys, `.env` files, private data. Deleting them in the next commit does **not** help: the old photo still has them. If it happens: make the key invalid at once, then clean up. Large data files don't belong there either.
:::

### A commit message that helps

Bad: "changes", "fix", "final2". Good: a short sentence in the command form that finishes *"If I take this commit, it will …"*: **"Round the bill to whole rupees"**. Below it, if needed, the reason. The *what* is in the code already, the *why* is not.

### When two people change the same line

Git asks you:

```sh
<<<<<<< HEAD
PRICE = 12
=======
PRICE = 14
>>>>>>> new-menu
```

Above is yours, below is theirs. Write how it should be, delete the three marker lines, `git add`, `git commit`. That's a **merge conflict**. No drama, only a question.

::: tip The detective
Something is broken, last week it still worked, and there were 200 commits in between. `git bisect` always takes the middle one and asks: good or bad? After 8 questions you have the guilty commit. That's binary search, chapter 51.
:::

## The watchman: CI

**CI** (continuous integration): with every push a fresh computer fetches your code and runs all checks. On GitHub you describe it in `.github/workflows/check.yml`:

```yaml
name: check
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python: ["3.12", "3.13", "3.14"]
    steps:
      - uses: actions/checkout@v5
      - uses: astral-sh/setup-uv@v7
      - run: uv sync --python ${{ matrix.python }}
      - run: uv run ruff check
      - run: uv run ruff format --check
      - run: uv run pytest -q
```

(The numbers behind the `@` grow. Look on the page of each action for the current one.)

The same three checks on your own computer, before the push:

```sh
uv run ruff check
uv run ruff format --check
uv run pytest -q
```
```out
All checks passed!
3 files already formatted
2 passed in 0.01s
```

```flow
Branch | a small change
Pull request | "please look at this"
CI | tests on three Pythons
Review | a person reads and asks
~ repair what they found
Merge | into main
```

::: job In the interview
"Tell me how your team ships code." The interviewer wants to hear this chain: small branches, a pull request, automatic tests, a review, merge, and what happens when it goes wrong (revert first, search for the cause later). And: "How do you review somebody else's code?" First, does it do the right thing? Then: is it tested, can I read it, does it break something? Style last, because the formatter does that.
:::

::: try Your first real package
Take one of your own small programs. `uv init --lib`, move the code in, write two tests, `uv build`. Then in a completely different folder: `uv run --with /path/to/dist/your.whl python`, and import it. The moment it works elsewhere is a good moment.
:::

::: can I can …
- [ ] name the job of `pyproject.toml` and the job of the lock file
- [ ] build a wheel and read its file name
- [ ] explain working folder, stage, commit and remote
- [ ] solve a merge conflict without fear
- [ ] say what CI does and why tests also run on a stranger's computer
:::

::: quiz
Q: Version 2.3.1 becomes 3.0.0. What must you expect?
A: The first number changed: old code that uses the package may break. Read the list of changes first.
Q: Why does the lock file belong in git?
A: So that everybody, also the CI computer, gets exactly the same versions. Otherwise "it works at my place" comes back.
Q: You committed an API key and pushed it. What is the first step?
A: Make the key invalid and create a new one. It's in the history and may have been read already.
Q: What is a branch, really?
A: A name that points to one commit. That's why it costs nothing to create one.
Q: A wheel ends in `py3-none-any`. Does it contain C++ code?
A: No. It runs with any Python 3 on any computer, so it's pure Python.
:::
