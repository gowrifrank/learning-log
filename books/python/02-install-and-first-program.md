# Install Python and say hello
> Ten minutes of preparation, then the oldest sentence in programming.

::: story The first words
"What do I say to it?" asks Meera.

"All programmers begin with the same words," writes Pixel. "Since 1978, when two men wrote a famous book about the language C. It is like breaking a coconut before a journey."

Meera types slowly, with one finger: `print("hello, world")`.

`hello, world` says the screen.

She looks at it for a long time. A machine has just done what she told it to do.
:::

## Way 1: try it without installing anything

Open a browser, go to [python.org/shell](https://www.python.org/shell/) or a notebook on [Google Colab](https://colab.research.google.com). Good for today. For the rest of the book, install it properly.

## Way 2: the proper way

You need two things: **Python** and an **editor**.

**1. Python, with uv.** `uv` is a small, fast helper that installs Python and later all packages. On macOS and Linux:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
uv python install 3.13
```

On Windows, in PowerShell:

```sh
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
uv python install 3.13
```

You can also take the normal installer from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add python.exe to PATH"** there.

**2. An editor.** [Visual Studio Code](https://code.visualstudio.com) is free. Install its extension *Python*.

## Your first file

1. Make a folder `chai`. Open it in VS Code (*File → Open Folder*).
2. Make a new file `hello.py`. The ending `.py` says: this is Python.
3. Type this:

```python
print("hello, world")
print("Chai is ready!")
```
```out
hello, world
Chai is ready!
```

4. Open the terminal (*Terminal → New Terminal*) and run it:

```sh
uv run hello.py
```

(or `python hello.py`, on some computers `python3 hello.py`).

## What you just wrote

```svg
<svg viewBox="0 0 640 150" width="600" xmlns="http://www.w3.org/2000/svg" fill="none">
<g font-family="Ubuntu Mono, monospace" font-size="34" font-weight="700">
<text x="120" y="62" fill="#76b900">print</text><text x="207" y="62" fill="#ffc53d">(</text><text x="226" y="62" fill="#38d5e8">"hello, world"</text><text x="466" y="62" fill="#ffc53d">)</text></g>
<g stroke-width="2"><path d="M163 74v22" stroke="#76b900"/><path d="M345 74v22" stroke="#38d5e8"/><path d="M475 74v22" stroke="#ffc53d"/></g>
<g font-size="14" text-anchor="middle"><text x="150" y="116" fill="#b6e34b">the tool: "show"</text><text x="335" y="116" fill="#38d5e8">a text, between quotes</text><text x="520" y="116" fill="#ffc53d">brackets: what the tool gets</text></g></svg>
```

- `print` is a **function**: a ready-made tool. It shows things on the screen. (It has nothing to do with paper.)
- The round brackets hand something to the tool.
- The quotes say: *this is text, take it as it is.* Without them Python looks for a box with that name.

## Two ways to talk to Python

| | A file (`.py`) | The REPL (`>>>`) |
|---|---|---|
| Start | `uv run hello.py` | type `uv run python` |
| Good for | real programs | trying one line, a small calculator |
| Shows results | only what you `print` | also the value of each line |
| Leave | ends by itself | type `exit()` |

REPL means *read, evaluate, print, loop*: it reads a line, does it, shows the result and asks for the next.

## Comments: notes for people

Everything after `#` is ignored by Python. It is for humans, mostly for you in three months.

```python
# The evening rush starts at 6 pm.
print("Open")      # the shutter goes up
# print("Closed")  this line is switched off
```
```out
Open
```

## Your first error (celebrate it)

Everybody makes hundreds of errors a week. The good ones read the message. Type this with the mistake:

```py
prnt("Chai is ready!")
```
```out
Traceback (most recent call last):
  File "hello.py", line 1, in <module>
    prnt("Chai is ready!")
    ^^^^
NameError: name 'prnt' is not defined. Did you mean: 'print'?
```

Read it **from the bottom up**: *what* went wrong (`NameError`: I do not know this name), then *where* (line 1). It even tells you what you probably meant.

| Message | Usual reason |
|---|---|
| `NameError` | a word is spelled wrong, or quotes are missing |
| `SyntaxError: '(' was never closed` | a bracket is missing |
| `SyntaxError: unterminated string literal` | a quote is missing |
| `IndentationError` | spaces at the beginning of the line are wrong |

::: warn Capital letters matter
`print`, `Print` and `PRINT` are three different words for Python. Only the first one exists.
:::

::: try Ten minutes
1. Print your name, your city and your favourite food on three lines.
2. Make the four errors of the table on purpose. Read each message.
3. Find out what `print()` with empty brackets does.
4. Print a small train with several `print` lines and the characters `[ ] o =`.
:::

::: can I can…
- run a `.py` file from the terminal
- say what brackets and quotes do in `print("hi")`
- use the REPL as a calculator
- read an error message from the bottom up
:::

::: quiz
Q: What is the difference between print("total") and print(total)?
A: The first shows the word total. The second looks for a box called total and shows what is in it.
Q: Where do you begin to read an error message?
A: At the last line: it says what went wrong. Then look at the line number above it.
Q: What does Python do with a line that starts with #?
A: Nothing. It is a comment for people.
Q: What does REPL stand for?
A: Read, evaluate, print, loop.
:::
