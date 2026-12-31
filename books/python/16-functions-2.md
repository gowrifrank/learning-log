# Functions as things
> A tool can be handed to another tool. That is where Python becomes elegant.

::: story The rule in the envelope
A porter must sort forty suitcases. "By weight?" he asks. "By colour? By owner?"

Meera does not explain. She gives him a closed envelope. In it lies a small rule: *look at the label, take the last word.* The porter does not need to know what the rule is good for. He applies it to each suitcase and sorts by what comes out.

"I gave him a *rule* as if it were a thing," she says.

"In Python a rule **is** a thing," writes Pixel.
:::

## Functions have names, and names are labels

```python
def ginger(x):
    return x + " with ginger"

make = ginger                         # no brackets: the tool itself, not its result
print(make("chai"))
tools = {"g": ginger, "u": str.upper, "n": len}
for key in "gun":
    print(key, "->", tools[key]("chai"))
```
```out
chai with ginger
g -> chai with ginger
u -> CHAI
n -> 4
```

`ginger("chai")` = use the machine. `ginger` = the machine itself. The brackets make the difference.

## Handing a function to a function

```python
bags = [("red", 12, "Asha"), ("blue", 7, "Chen"), ("green", 21, "Bilal")]

def weight(bag):
    return bag[1]

print(sorted(bags, key=weight))
print(max(bags, key=weight)[2], "has the heaviest one")
print(sorted(bags, key=lambda bag: bag[2])[0])
```
```out
[('blue', 7, 'Chen'), ('red', 12, 'Asha'), ('green', 21, 'Bilal')]
Bilal has the heaviest one
('red', 12, 'Asha')
```

`key=weight` is the envelope. `lambda bag: bag[2]` is the same thing without a name: *"for a bag, take bag[2]"*. A lambda can hold only one expression. If it needs a name or a second line, use `def`.

`map` and `filter` do the same trick (`list(map(int, ["3", "4"]))`). For everything else most Python people prefer comprehensions.

## Any number of arguments

```python
def total(*prices, discount=0):               # * collects everything into a tuple
    return sum(prices) - discount

def label(**info):                            # ** collects named ones into a dictionary
    return ", ".join(f"{k}: {v}" for k, v in info.items())

print(total(12, 20, 5), total(12, 20, discount=2), total())
print(label(name="Asha", train=12633))

numbers, extra = [4, 5, 6], {"discount": 1}
print(total(*numbers, **extra))               # in a CALL the stars do the opposite: unpack
```
```out
37 30 0
name: Asha, train: 12633
14
```

| Where | `*` | `**` |
|---|---|---|
| in `def` | collect the rest into a tuple | collect named ones into a dict |
| in a call | spread a list | spread a dict |

::: tip Force people to use names
Everything after a lone `*` must be given by name: `def book(seat, *, window=False)`. Then nobody writes the unreadable `book(12, True)`.
:::

## Type hints: a label on the funnel

```python
def pay(glasses: int, price: float = 12.0, name: str | None = None) -> str:
    who = name or "guest"
    return f"{who} pays {glasses * price:.0f}"

print(pay(3), "|", pay(2, name="Asha"))
```
```out
guest pays 36 | Asha pays 24
```

Python does **not** check these hints when the program runs. They are for people, for your editor (it can now help you while typing) and for checkers like `mypy` or `pyright`, which find mistakes before the program starts. More in chapter 23.

## Where does Python look for a name?

In four places, from inside to outside, called **LEGB**:

```layers
Local | inside this function
Enclosing | in the function around it
Global | in this file
Built-in | Python's own: print, len, sum …
```

```python
x = "global"
def outer():
    x = "enclosing"
    def inner():
        return x                 # not found locally, so look one level out
    return inner()
print(outer(), x)
```
```out
enclosing global
```

This also explains a famous error. If a function *assigns* to a name anywhere, the name is local in the **whole** function:

```python
sold = 5
def sell():
    try:
        print(sold)              # looks for the LOCAL sold, which has no value yet
        sold = sold + 1
    except UnboundLocalError as e:
        print("UnboundLocalError")
sell()
```
```out
UnboundLocalError
```

## A first look at recursion: a function that calls itself

```python
def countdown(n):
    if n == 0:                    # 1. when do I stop?
        return "Departure!"
    return f"{n} " + countdown(n - 1)     # 2. a smaller problem of the same kind

print(countdown(5))
```
```out
5 4 3 2 1 Departure!
```

Two parts, always: the **stop** and the **smaller problem**. Chapter 49 is about nothing else. For now only be amazed that it works.

## Pure functions

A function is **pure** if its result depends only on its arguments, and if it changes nothing outside.

| Pure | Not pure |
|---|---|
| `def area(w, h): return w * h` | reads the clock, a file or a random number |
| easy to test, safe to repeat | prints, changes a list, sends a mail |

A program needs both. Keep the calculations pure and collect the messy things at the edge. This one habit makes the biggest difference between a program that you can still change in a year and one that you are afraid of.

::: job In the interview
**"What is a higher-order function?"** One that takes a function or returns one. `sorted(…, key=…)` takes one; decorators (chapter 25) do both. **"What are \*args and \*\*kwargs?"** Collecting arguments into a tuple and a dictionary, mostly to pass them on unchanged to another function.
:::

::: can I can…
- hand a function over without calling it by accident
- write a `key=` with def and with lambda
- explain the star in a def and in a call
- say in which order Python looks for a name
:::

::: quiz
Q: What is the difference between key=weight and key=weight()?
A: The first hands over the function. The second calls it at once (here: an error, because the bag is missing).
Q: Sort words by length, equal lengths by alphabet.
A: sorted(words, key=lambda w: (len(w), w))
Q: def f(a, *b): what is b in f(1), and in f(1, 2, 3)?
A: () and (2, 3).
Q: Are type hints checked when the program runs?
A: No. They help people, editors and separate checking programs.
Q: What makes a function pure?
A: The result depends only on the arguments, and nothing outside is changed.
:::
