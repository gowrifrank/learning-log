# Twelve things to build
> Problems make you quick. Projects make you a programmer.

::: story The shelf
Above Raju's stove there's a shelf with things Meera has made: a crooked wooden box, a lamp that wobbles, a clock that runs backwards, and right at the end a small table that everybody admires.

"Shall I throw the box away?" she asks. "It's embarrassing."

"Don't you dare," says Raju. "Without the box there'd be no table."
:::

A project teaches what no book can: choosing for yourself, getting stuck without there being a solution on the next page, and **finishing**.

## The rules

1. **Something you want yourself.** Then you'll carry on when it gets hard.
2. **Tiny first.** On the very first evening something must run, even if it's ugly.
3. **One step, one commit** (chapter 36). One thing that works, then the next.
4. **A README with three things:** what it does, a picture, how to start it.
5. **Tests for the heart of it** (chapter 27). Not for everything, but for what must never break.
6. **Finished is better than large.** Three finished small ones say more than one gigantic ruin.

## The list

| # | Project | You practise | Chapters |
|---|---|---|---|
| 1 | **Guess my number**, and then the program guesses yours | loops, halving | 8, 51 |
| 2 | **Chai till**: bills, daily report, CSV | functions, files, tests | 15, 18, 27 |
| 3 | **Tidy up**: sort a downloads folder by type and month; `--dry-run` only shows what it would do | `pathlib`, command line, being careful | 20, 28 |
| 4 | **Vocabulary box** that knows when you forget | heap, dates, JSON | 54, 74 |
| 5 | **Snake** in a window, with a robot that plays by itself | classes, game loop, BFS | 21, 61 |
| 6 | **Weather diary**: fetches data daily, stores it, draws it | web API, SQLite, pandas | 30, 35 |
| 7 | **Word search engine** over your own notes | dict of words → places, trie | 42, 55 |
| 8 | **Route finder** with real streets of your town (OpenStreetMap) | Dijkstra, A* | 63 |
| 9 | **Sudoku solver**, and a generator with exactly one solution | backtracking, bits | 56, 59 |
| 10 | **Small spreadsheet** (below!) | graph, order, parser | 62, 46 |
| 11 | **Recognise digits** with a network of your own, first in pure NumPy, then in PyTorch | matrices, learning | 34, 35 |
| 12 | **Your own little language**: numbers, variables, `if`, loops | parser, trees, recursion | 46, 49, 52 |

1 to 4: a weekend each. 5 to 9: one or two weeks. 10 to 12: until it's good.

## One of them, right to the end: a small spreadsheet

You know the cells: A1 contains 40, B1 contains 10, C1 contains `=A1*B1`. If you change A1, C1 changes. How does it know?

**The idea:** every formula points to other cells. That's a **graph** (chapter 61). To calculate, you first need the cells you depend on: **topological order** (chapter 62). And if somebody writes `A1 = B1` and `B1 = A1`? A circle! Must be noticed.

**Evening 1:** the heart, without a window, without files.

```python
import ast, operator, re

DO = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
      ast.Div: operator.truediv, ast.USub: operator.neg}

class Sheet:
    def __init__(self): self.cells = {}                        # "A1" -> what somebody typed
    def __setitem__(self, name, typed): self.cells[name] = typed
    def __getitem__(self, name): return self.value(name, ())

    def value(self, name, way):                                # way: the cells that are waiting for me right now
        if name in way: raise ValueError("circle: " + " → ".join((*way[way.index(name):], name)))
        typed = self.cells.get(name, 0)
        if not (isinstance(typed, str) and typed.startswith("=")): return typed
        return self.calc(ast.parse(typed[1:], mode="eval").body, (*way, name))

    def calc(self, node, way):                                 # walk through the tree of the formula
        match node:
            case ast.Constant(value=int() | float() as x): return x
            case ast.Name(id=name) if re.fullmatch(r"[A-Z]+[1-9]\d*", name): return self.value(name, way)
            case ast.BinOp() if type(node.op) in DO:
                return DO[type(node.op)](self.calc(node.left, way), self.calc(node.right, way))
            case ast.UnaryOp() if type(node.op) in DO: return DO[type(node.op)](self.calc(node.operand, way))
            case _: raise ValueError("I don't know that: " + ast.unparse(node))

s = Sheet()
s["A1"], s["B1"], s["C1"], s["D1"] = 40, 10, "=A1*B1", "=C1-(C1+100)/4"
print(s["C1"], s["D1"]); s["A1"] = 60; print(s["C1"], s["D1"])
s["A1"] = "=D1"
for cell, formula in (("C1", None), ("E1", "=__import__('os')")):
    if formula: s[cell] = formula
    try: print(s[cell])
    except ValueError as e: print(e)
```
```out
400 275.0
600 425.0
circle: C1 → A1 → D1 → C1
I don't know that: __import__('os')
```

Thirty lines, and the heart beats. Look what's in it: a class with dunder methods (22), `match` (7), a tree (52), recursion (49), a graph with a search for circles (62).

::: warn Why not simply eval()?
`eval("__import__('os').remove(…)")` would do everything a user types, **including deleting your files**. Our own `calc` only knows numbers, cells and five signs. Everything else is refused. Never run `eval` on text from other people.
:::

**Evening 2:** tests. The two examples above, the circle, dividing by zero, an empty cell.

**Evening 3:** `=SUM(A1:A9)`. One more `case` (`ast.Call`), and before that turn `A1:A9` into a list with a regular expression (chapter 29).

**Evening 4:** it gets slow with long chains, because C1 is calculated again for everyone who asks. Remember results (chapter 65), and when something changes, forget only those that depend on it (BFS over the arrows, backwards).

**Evening 5:** load and save as CSV. Then a small window (`tkinter`) or a web page.

**Evening 6:** README, picture, upload. Show it to somebody, and **watch without a word** how they use it. That's the most honest test in the world.

## What makes a project good to show

| Rather not | Better |
|---|---|
| "A to-do app" | "I kept forgetting which spices were running out, so …" |
| 40 half-finished projects | three that start with one command |
| "uses AI" | "recognises 97 of 100 of my own handwritten digits; it confuses 4 and 9" |
| a wall of text | one picture, three sentences |
| code from a video | your own idea, even if it's small |

And one paragraph that almost nobody writes: **"What I'd do differently today."** It shows more understanding than all the rest.

::: tip Helping others counts, too
Find a mistake in the instructions of a package you use, and fix it. That's how nearly everybody starts with open source: a missing word, a broken example. You learn how large projects work, and a stranger says thank you.
:::

## And the assistant?

Today an AI model writes a small program in seconds. Is it still worth learning? Yes, and more than before: somebody has to say **what** should be built, see whether it's **right**, and find out **why** it's failing at night.

| Good while learning | Not so good while learning |
|---|---|
| "Explain this error message to me" | "Write it for me" |
| "What tests am I missing?" | copying code you couldn't explain |
| "Which three ways are there, and what do they cost?" | asking before you've tried for 20 minutes |
| "Look over it: what would you do differently?" | believing it without running it |

A simple test: could you write it again tomorrow without help? If not, you've got a program, but you haven't learnt anything yet.

::: can I can …
- name one thing I want to build myself, in one sentence
- say what should run on the first evening
- explain how a spreadsheet knows what depends on what
- say why `eval` on other people's text is dangerous
:::

::: quiz
Q: Your project gets bigger and bigger, and nothing is finished. What do you do?
A: Cut. What's the smallest version that's useful to somebody? Finish that one, upload it, and only then go on.
Q: C1 = A1 + B1, B1 = C1. What must the program do?
A: Notice the circle and say it, instead of calling itself for ever.
Q: You've got one evening. README or one more feature?
A: README. Without it nobody will ever see the features.
Q: When does a project count as finished?
A: When a stranger can start it with the README, without asking you.
:::
