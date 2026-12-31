# Dataclasses, enums and types
> Less typing, more meaning. Let the computer check what you meant.

::: story The clerk who checks forms
At the post office sits a clerk who never carries a parcel. He only looks at the forms. "Weight is missing." "You wrote *Tuesday* where the number should be." Annoying? Once a parcel for Salem in India went to Salem in America. Since then nobody has complained about him.

Python can have such a clerk. It costs nothing, and it works before the train leaves.
:::

## Dataclass: the form in four lines

```python
from dataclasses import dataclass, field, replace

@dataclass
class Order:
    name: str
    glasses: int = 1
    extras: list[str] = field(default_factory=list)      # a fresh list for each order

    def total(self) -> int:
        return self.glasses * 12 + len(self.extras) * 3

a = Order("Asha", 2, ["ginger"])
print(a, a.total())
print(Order("Chen") == Order("Chen"))
print(replace(a, glasses=5))                             # a copy with one change
```
```out
Order(name='Asha', glasses=2, extras=['ginger']) 27
True
Order(name='Asha', glasses=5, extras=['ginger'])
```

You get `__init__`, `__repr__` and `__eq__` as a present. A plain `extras: list = []` is refused by Python itself: it knows the trap of the shared list.

| Option | Effect |
|---|---|
| `@dataclass(frozen=True)` | cannot be changed; may go into sets and be a key |
| `@dataclass(order=True)` | can be sorted, field by field |
| `@dataclass(slots=True)` | smaller and a little faster |
| `@dataclass(kw_only=True)` | all fields must be named |

```python
@dataclass(frozen=True, order=True)
class Point:
    x: int
    y: int
seen = {Point(1, 2), Point(1, 2), Point(0, 5)}
print(len(seen), min(seen))
```
```out
2 Point(x=0, y=5)
```

## Enum: a closed list of words

`status = "delayd"`. One letter is missing, and no `if` will ever be true. Text is a bad place for a choice of three.

```python
from enum import Enum, auto

class Status(Enum):
    ON_TIME = auto()
    DELAYED = auto()
    CANCELLED = auto()

def board(s: Status) -> str:
    match s:                                    # Python's railway switch
        case Status.ON_TIME:   return "platform 1"
        case Status.DELAYED:   return "drink a chai"
        case Status.CANCELLED: return "drink two"

print(board(Status.DELAYED), [s.name for s in Status])
```
```out
drink a chai ['ON_TIME', 'DELAYED', 'CANCELLED']
```

`Status.DELAYD` is an error **at once**. That is the point.

## match can do more than compare

```python
def read(command):
    match command.split():
        case ["sell", drink]:                 return f"1 {drink}"
        case ["sell", drink, n] if n.isdigit(): return f"{n} {drink}"
        case ["quit" | "exit"]:               return "bye"
        case _:                               return "?"
print([read(c) for c in ["sell chai", "sell milk 3", "exit", "dance"]])
```
```out
['1 chai', '3 milk', 'bye', '?']
```

It looks at the **shape** of the data and puts the parts into names. `_` is "anything else".

## Type hints, properly

```python
from collections.abc import Callable, Iterable

Price = float                                                     # a name for a type
def cheapest(menu: dict[str, Price], limit: Price | None = None) -> str | None:
    fits = [k for k, p in menu.items() if limit is None or p <= limit]
    return min(fits, key=menu.__getitem__, default=None)

def apply_all(xs: Iterable[int], f: Callable[[int], int]) -> list[int]:
    return [f(x) for x in xs]

print(cheapest({"chai": 12, "milk": 15}), cheapest({"milk": 15}, 10), apply_all((1, 2), lambda x: x * 10))
```
```out
chai None [10, 20]
```

| Hint | Reads as |
|---|---|
| `list[int]`, `dict[str, float]`, `set[str]` | what is in the box |
| `tuple[int, str]`, `tuple[int, ...]` | exactly two; any number of ints |
| `int \| None` | an int, or nothing |
| `Callable[[int], str]` | a function: int in, str out |
| `Iterable[int]` | anything you can loop over |
| `Literal["r", "w"]` | only these values |
| `Any` | the clerk closes his eyes |

**Rule for the funnel and the chute:** take in what is *general* (`Iterable`), give out what is *exact* (`list[int]`).

Then the clerk checks:

```sh
uv add --dev pyright ruff
uv run pyright          # finds: "str" is not assignable to "int", line 14
uv run ruff check --fix # finds unused imports, risky habits, and much more
```

## Generic: works for every kind

```python
def first[T](items: list[T]) -> T:            # T = "whatever it is, the same comes out"
    return items[0]

class Stack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []
    def push(self, x: T) -> None: self._items.append(x)
    def pop(self) -> T: return self._items.pop()

s = Stack[int](); s.push(4); s.push(7)
print(first(["a", "b"]), s.pop())
```
```out
a 7
```

(This short way of writing exists since Python 3.12. In older code you will see `T = TypeVar("T")`.)

## Protocol: "whoever can do this is welcome"

In Python nobody asks for your family tree. *If it walks like a duck and quacks like a duck, it is a duck.* A `Protocol` writes this down:

```python
from typing import Protocol

class HasArea(Protocol):
    def area(self) -> float: ...

class Square:                                  # does not inherit from anything
    def __init__(self, a): self.a = a
    def area(self): return self.a ** 2

def total_area(shapes: list[HasArea]) -> float:
    return sum(s.area() for s in shapes)

print(total_area([Square(2), Square(3)]))
```
```out
13
```

An abstract class says "you must *belong* to us". A protocol says "you must be *able* to do this". For parts that come from other people's code the protocol is usually nicer.

::: tip Data from outside
Type hints are not checked while running. If data comes from strangers (a web form, a JSON file), use a library like **pydantic**: it looks like a dataclass but really checks and converts each field.
:::

::: job In the interview
**"Are type hints worth it in Python?"** In a script of 30 lines, hardly. In a project with several people, yes: the editor completes, the checker finds mistakes before the tests do, and the signature explains the function. Mention that they do not make the program faster or safer *while it runs*.
:::

::: can I can…
- write a dataclass with a default list
- say why an enum beats a text
- read the hint `dict[str, list[int]] | None`
- explain a protocol with the duck
:::

::: quiz
Q: Which three methods does @dataclass write for you?
A: __init__, __repr__ and __eq__.
Q: Which option lets the object be a dictionary key?
A: frozen=True
Q: Why Status.DELAYED and not "delayed"?
A: A typing mistake is an error at once, and the list of possible values is written down in one place.
Q: What is the difference between an abstract class and a Protocol?
A: The abstract class wants inheritance. The protocol only asks whether the methods exist.
:::
