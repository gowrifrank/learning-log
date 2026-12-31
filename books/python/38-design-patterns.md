# Building big: clean code and design patterns
> A small program must work. A big one must also survive being changed.

::: story The stall that grew
At first the stall sold chai. One `if` was enough. Then came samosas, then discounts for school children, then online payment, then a second stall. Every wish became one more `if` in the same function. Now it's 600 lines long. Bittu wants to add lassi and breaks the discount for children.

"It isn't *wrong*", says Meera. "It's only that everything holds on to everything."
:::

Good structure has one goal: **a new wish should mean new code, not surgery on the old.**

## Three words that explain almost everything

| Word | Meaning | Test |
|---|---|---|
| **Cohesion** | things that belong together live together | "What does this class do?" fits in one sentence without *and* |
| **Coupling** | how much parts know about each other: as little as possible | can I change A without opening B? |
| **Interface** | what a part promises, not how it does it | can I swap it for another one? |

## From if-mountain to swappable parts: strategy

Before:

```py
def price(total, kind):
    if kind == "child": return total * 0.8
    elif kind == "staff": return total * 0.5
    elif kind == "festival": return total - 10 if total > 100 else total
    # ... and with every idea one more
```

After: every rule is a function. Functions are things you can pass on (chapter 17):

```python
from typing import Callable
Rule = Callable[[float], float]

def child(t: float) -> float: return t * 0.8
def staff(t: float) -> float: return t * 0.5
def festival(t: float) -> float: return t - 10 if t > 100 else t

def pay(total: float, *rules: Rule) -> float:
    """The lowest price that one of the rules gives."""
    return min([total, *(r(total) for r in rules)])

print(pay(120, child, festival), pay(50, festival), pay(50))
```
```out
96.0 50 50
```

`pay` never has to change again. That's the **strategy** pattern. In Java it needs an interface and three classes, in Python a function is enough.

::: key SOLID, in the language of the stall
- **S**ingle responsibility: whoever cooks doesn't do the books.
- **O**pen/closed: new dish = new recipe card, don't rebuild the stove.
- **L**iskov: whoever stands in for uncle Raju must be able to do all he promises. No "chai yes, but not on Mondays".
- **I**nterface segregation: a guest needs a menu, not the key to the till.
- **D**ependency inversion: the stall needs "someone who takes money", not "this one card reader".
:::

## The parts come from outside: dependency injection

```python
from typing import Protocol

class Payment(Protocol):                       # the promise
    def charge(self, rupees: int) -> bool: ...

class Cash:
    def charge(self, rupees: int) -> bool:
        print(f"{rupees} rupees into the tin"); return True

class FakePayment:                             # for the tests: no real money
    def __init__(self): self.seen = []
    def charge(self, rupees: int) -> bool:
        self.seen.append(rupees); return True

class Stall:
    def __init__(self, payment: Payment): self.payment = payment      # comes from outside
    def sell(self, *prices: int) -> str:
        return "enjoy!" if self.payment.charge(sum(prices)) else "sorry"

print(Stall(Cash()).sell(12, 15))
fake = FakePayment(); Stall(fake).sell(12, 12); print(fake.seen)
```
```out
27 rupees into the tin
enjoy!
[24]
```

The stall doesn't create its payment machine, it's **handed** one. Therefore you can test it without real money. The same trick lets one robot program drive a real arm in the morning and a simulated one in the evening.

## Six patterns you really meet

**1. Factory: one place that decides what gets built.**

```python
SHAPES = {}
def register(name):                            # a decorator with a register (chapter 25)
    def put(cls): SHAPES[name] = cls; return cls
    return put

@register("circle")
class Circle:
    def __init__(self, r): self.r = r
    def area(self): return round(3.14159 * self.r ** 2, 2)

@register("square")
class Square:
    def __init__(self, a): self.a = a
    def area(self): return self.a ** 2

def build(config):                             # e.g. from a YAML file
    config = dict(config)
    return SHAPES[config.pop("type")](**config)

print([build(c).area() for c in ({"type": "circle", "r": 2}, {"type": "square", "a": 3})])
```
```out
[12.57, 9]
```

This is how large machine learning projects work: the config file says `type: resnet50`, the register finds the class.

**2. Observer: "tell me when something happens."**

```python
class Bell:
    def __init__(self): self.listeners = []
    def subscribe(self, f): self.listeners.append(f)
    def ring(self, what):
        for f in self.listeners: f(what)

bell = Bell()
bell.subscribe(lambda t: print("Raju puts on water for", t))
bell.subscribe(lambda t: print("Meera counts cups for", t))
bell.ring("the 5:20 train")
```
```out
Raju puts on water for the 5:20 train
Meera counts cups for the 5:20 train
```

The bell doesn't know who listens. The topics in ROS 2 are the same idea on a large scale.

**3. Adapter: a plug between two that don't fit.** The new card reader has `pay(paise)`, the stall wants `charge(rupees)`. Write a small class that translates. Leave both sides alone.

**4. Decorator:** you know it from chapter 25: wrap something around, without opening it.

**5. State machine: one state at a time, clear ways between them.**

```python
WAYS = {("closed", "coin"): "open", ("open", "push"): "closed",
        ("open", "coin"): "open", ("closed", "push"): "closed"}
state = "closed"
for event in ["push", "coin", "push", "push"]:
    state = WAYS[state, event]
    print(event, "->", state, end="; ")
print()
```
```out
push -> closed; coin -> open; push -> closed; push -> closed;
```

The turnstile of the station in one table. Robots love this: *search → reach → grip → lift*, and for every state a way out in case it goes wrong.

**6. Singleton: only one of it.** In Python a module is one already: it's only loaded once. A special class for it is almost always a sign of too much Java.

::: warn The other illness: too much architecture
`AbstractChaiFactoryProviderManager` for a program with 80 lines is just as sick as 600 lines of `if`. The rule of three: the first time, just write it. The second time, grit your teeth. The **third** time, build the general solution. Until then you're only guessing what will be needed.
:::

## Bad smells, and what helps

| Smell | Medicine |
|---|---|
| function longer than one screen | split it, each part gets a name |
| five arguments that always travel together | a `dataclass` |
| `if type(x) == …` in many places | a method in each class, or a register |
| the same block three times | one function |
| a comment that explains a confusing line | rewrite the line |
| one change needs seven files | they belong together: move them |
| a function that asks *and* changes | make two of it |

**Refactoring** means: change the structure, not the behaviour. Only with tests, and in small steps: green, change, green.

## Fail early, fail loudly

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Order:
    item: str
    count: int
    def __post_init__(self):
        if self.count < 1: raise ValueError(f"count must be 1 or more, not {self.count}")

try: Order("chai", 0)
except ValueError as e: print("refused:", e)
```
```out
refused: count must be 1 or more, not 0
```

An `Order` that exists is a valid order. Nobody further down has to check again. The mistake shows up where it was made, not three rooms further on.

::: job In the interview
The *object-oriented design* round: "Design a parking garage" (or a vending machine, a lift, a card game). Don't start with patterns. **1.** Ask: how many floors, which vehicles, who pays when? **2.** Write down the nouns (Garage, Floor, Spot, Vehicle, Ticket) and the verbs (park, leave, pay). **3.** Say who owns what. **4.** Write one path all the way through: car comes, gets a spot, drives off, pays. **5.** Only then: "And if electric cars arrive?" If your design can take that with new code, you've shown exactly what they were looking for.
:::

::: try Design it on paper
A drinks machine. Which states does it have? Which events? Draw the table like that of the turnstile, before you write a line. What happens with a coin while a drink is coming out?
:::

::: can I can …
- [ ] explain cohesion and coupling with the stall
- [ ] replace a mountain of `if` with functions or a register
- [ ] hand in a dependency from outside and test with a fake one
- [ ] draw a state machine as a table
- [ ] say when a pattern would be too much
:::

::: quiz
Q: What does "new code, not surgery" mean?
A: A new wish is met by adding a part (a new rule, a new class) and not by changing working code.
Q: Why does the stall get its payment machine from outside?
A: So that it can be swapped: cash, card, or a fake one in the test. The stall only knows the promise `charge`.
Q: Which pattern hides behind ROS topics and buttons in an app?
A: Observer (publish and subscribe): the sender doesn't know who is listening.
Q: What must you have before you refactor?
A: Tests. They show that the behaviour has stayed the same.
Q: Why does Python rarely need the singleton pattern?
A: A module is loaded only once and then shared by all. That's already "only one of it".
:::
