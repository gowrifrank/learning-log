# True, false and decisions
> The moment a program begins to think.

::: story The rules of the stall
Uncle Raju has rules, and he applies them without thinking:

*Railway staff pay 10 rupees. Children under five drink milk for free. If it is raining, everybody gets a biscuit. If somebody is a child **and** wet, they get two.*

"That is not a feeling," says Pixel. "Those are questions with only two answers. I love those."
:::

## Two values: True and False

Every decision begins with a question that is either `True` or `False`. This type is called `bool` (Boolean), after George Boole, who invented calculating with yes and no in 1847.

```python
age = 4
print(age < 5, age == 5, age != 5, age >= 4)
print(type(age < 5))
```
```out
True False True True
<class 'bool'>
```

| Sign | Question |
|---|---|
| `==` | equal? |
| `!=` | different? |
| `<` `>` | smaller? larger? |
| `<=` `>=` | at most? at least? |

::: warn = and == are not brothers
`age = 5` is an order: put 5 there. `age == 5` is a question: is it 5? In an `if`, Python stops you with a *SyntaxError* when you mix them up. Say "is equal to" aloud when you type `==`.
:::

## if, elif, else

```python
def price_for(age, staff):                # def makes a tool of your own: chapter 15
    if age < 5:
        return 0
    elif staff:
        return 10
    else:
        return 12

print(price_for(3, False), price_for(30, True), price_for(30, False))
```
```out
0 10 12
```

```flow
age < 5? | yes: 0 rupees, done
staff? | only asked if the answer above was no: 10 rupees, done
else | everybody who is left: 12 rupees
```

- Python goes from top to bottom and takes the **first** door that is open. The others are not even looked at.
- The colon `:` says "now comes a block". The four spaces show what belongs to it.
- `elif` and `else` are optional.

::: key Order matters
Put the *special* case first and the *general* one last. If you ask "older than 3?" before "older than 60?", grandmother never gets her discount.
:::

The same, many ifs or one chain?

```python
marks = 95
if marks > 40: print("passed")            # three separate questions: all are asked
if marks > 60: print("good")
if marks > 90: print("excellent")
print("---")
if marks > 90: print("excellent")         # one chain: only the first true door
elif marks > 60: print("good")
elif marks > 40: print("passed")
```
```out
passed
good
excellent
---
excellent
```

## and, or, not

| | is True when |
|---|---|
| `a and b` | both are true |
| `a or b` | at least one is true |
| `not a` | a is false |

```python
child, raining = True, True
biscuits = 0
if raining:
    biscuits = 1
if child and raining:
    biscuits = 2
print("biscuits:", biscuits)
hour = 18
print("rush hour:", 17 <= hour < 20)      # like in maths: a chain of comparisons
print("weekend or holiday:", False or True, "| closed:", not True)
```
```out
biscuits: 2
rush hour: True
weekend or holiday: True | closed: False
```

::: warn The famous "or" trap
```py
if drink == "chai" or "coffee":      # always true!
    print("hot drink")
```
Python reads: `(drink == "chai") or ("coffee")`. And a non-empty text counts as true. Correct is `drink == "chai" or drink == "coffee"`, or much nicer: `drink in ("chai", "coffee")`. Everybody falls into this one. Twice.
:::

## What counts as true?

You may put any value into an `if`. Empty things and zero are false, everything else is true:

| False | True |
|---|---|
| `0`, `0.0`, `""`, `[]`, `{}`, `None`, `False` | everything else, also `"0"`, `" "`, `[0]`, `-1` |

So `if orders:` means "if there are any orders". Short and common.

`and` and `or` are lazy: they stop as soon as the answer is clear (*short circuit*). That protects you:

```python
glasses, money = 0, 120
if glasses != 0 and money / glasses > 10:     # the division never happens when glasses is 0
    print("good price")
else:
    print("nothing sold")
name = "" or "guest"                          # or gives the first true VALUE
print(name)
```
```out
nothing sold
guest
```

## Two short forms

```python
temperature = 34
drink = "lassi" if temperature > 30 else "chai"      # one-line choice
print(drink)

command = "coffee"
match command:                                       # many cases, since Python 3.10
    case "chai" | "tea":
        print("12 rupees")
    case "coffee":
        print("20 rupees")
    case _:
        print("we do not have that")
```
```out
lassi
20 rupees
```

## Flat is better than deep

Beginners build stairs of ifs. Professionals send the special cases home first (*guard clauses*):

```py
def serve(customer):
    if not customer.has_ordered:
        return "Please order first."
    if customer.money < 12:
        return "Not enough money."
    return "Here is your chai."          # the normal case stands alone, not indented
```

::: try Leap year
A year has 29 February days if it can be divided by 4, but not by 100, except when it can be divided by 400. Write it as one line with `and`, `or`, `not`. Test 2024 (yes), 1900 (no), 2000 (yes), 2026 (no).
:::

::: can I can…
- explain the difference between = and ==
- say which door of an if/elif/else chain is taken
- avoid the "or" trap
- list five values that count as false
:::

::: quiz
Q: x = 7. What is 5 < x < 7?
A: False: 7 is not smaller than 7.
Q: What is wrong with: if color == "red" or "blue": ?
A: It is always true, because the text "blue" alone counts as true. Write color in ("red", "blue").
Q: Is bool("False") True or False?
A: True. It is a text that is not empty.
Q: Write the leap year rule in one line.
A: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
Q: Why is `if n != 0 and 10 / n > 2` safe for n = 0?
A: and stops at the first false part, so the division is never done.
:::
