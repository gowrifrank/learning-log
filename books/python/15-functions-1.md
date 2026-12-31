# Functions: tools you build yourself
> Write it once, give it a name, use it for ever.

::: story The chai machine
Every day the same: water, tea, sugar, milk, wait, pour. Bittu asks the same questions every morning.

Uncle Raju builds a machine. On top a funnel: *how many glasses? how much sugar?* In the middle a closed box. Below a tap where the finished chai comes out.

"How does it work inside?" asks a customer.

"You do not need to know," says uncle Raju. "Put something in at the top, take something out at the bottom."
:::

That is a **function**. In at the top, out at the bottom.

```python
def make_chai(glasses, sugar=1):
    """Return the shopping list for some glasses of chai."""
    tea = glasses * 2
    spoons = glasses * sugar
    return f"{tea} g tea, {spoons} spoons of sugar"

print(make_chai(3))                # sugar has a default value: 1
print(make_chai(3, 2))
print(make_chai(sugar=0, glasses=5))     # by name, in any order
```
```out
6 g tea, 3 spoons of sugar
6 g tea, 6 spoons of sugar
10 g tea, 0 spoons of sugar
```

| Word | Means |
|---|---|
| `def` | I define a tool |
| `glasses`, `sugar` | **parameters**: the openings of the funnel |
| `3`, `2` | **arguments**: what you throw in |
| `"""…"""` | docstring: the note on the machine |
| `return` | what comes out at the tap |

`def` only *builds* the machine. Nothing happens until you *call* it, with brackets.

## return is not print

The most important line of this chapter. `print` shows something to a **person**. `return` gives something to the **program**.

```python
def shout(x):
    print(x * 2)             # shows it, gives nothing back

def double(x):
    return x * 2             # gives it back, shows nothing

a = shout(5)
b = double(5)
print(a, b)
print(double(double(5)) + 1)          # only returned values can be used further
```
```out
10
None 10
21
```

`a` is `None`: Python's word for "nothing". A function without `return` gives `None`.

::: key A good tool returns
Let functions calculate and return. Let only the outermost part of the program print. Then every tool can be used again, and tested.
:::

`return` also **ends** the function at once. Nothing after it is done:

```python
def first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n             # found: leave the loop AND the function
    return None                  # only reached when nothing was found

print(first_even([3, 7, 8, 10]), first_even([1, 3]))
```
```out
8 None
```

::: warn The return inside the loop
Beginners often write `else: return None` *inside* the loop. Then the function gives up after the very first number. The "nothing found" belongs **behind** the loop.
:::

## What happens in the box stays in the box

Names that you make inside a function live only there (**local**). They disappear when the function ends.

```python
milk = 10                       # outside: global
def pour():
    milk = 3                    # a new, local label with the same name
    return milk
print(pour(), milk)             # the outer milk has not changed
```
```out
3 10
```

A function can *read* outer names, but it should not depend on them. Give it what it needs as arguments, and take back what it returns. (`global milk` would let it change the outer one. You will need that almost never.)

## Lists are handed over as they are

```python
def add_guest(guests, name):
    guests.append(name)             # changes the list of the caller!

def with_guest(guests, name):
    return guests + [name]          # makes a new list

party = ["Asha"]
add_guest(party, "Bilal")
bigger = with_guest(party, "Chen")
print(party, bigger)
```
```out
['Asha', 'Bilal'] ['Asha', 'Bilal', 'Chen']
```

The function gets a second label on the **same** list (chapter 10). Both ways are allowed. Decide on purpose, and say it in the docstring.

::: warn The default value that remembers
```py
def add(name, guests=[]):       # the list is built ONCE, when def is read
    guests.append(name)
    return guests
```
`add("Asha")` gives `["Asha"]`, and then `add("Bilal")` gives `["Asha", "Bilal"]`! Write `guests=None` and inside: `if guests is None: guests = []`. A favourite interview question.
:::

## How to cut a problem into functions

*"Read a bill, add up the prices, subtract 10% above 200 rupees, print it nicely."* The commas show you the functions:

```python
def total(items):
    return sum(price * amount for price, amount in items)

def discount(amount, limit=200, percent=10):
    return amount * percent / 100 if amount > limit else 0

def bill(items):
    t = total(items)
    d = discount(t)
    return f"sum {t}, discount {d:.2f}, to pay {t - d:.2f}"

print(bill([(12, 10), (20, 6)]))
print(bill([(12, 2)]))
```
```out
sum 240, discount 24.00, to pay 216.00
sum 24, discount 0.00, to pay 24.00
```

| Sign of a good function | Sign of a bad one |
|---|---|
| does **one** thing | has "and" in its name |
| the name is a verb: `count_seats` | is called `do_stuff` |
| fits on the screen | needs scrolling |
| same input, same output | depends on hidden global names |

::: job In the interview
**"Is Python call by value or call by reference?"** Neither fits. Python hands over the *label's target* (call by object reference). If the function changes the object (append), the caller sees it. If the function moves its own label (`x = …`), the caller sees nothing.
:::

::: can I can…
- write a function with a default value and call it by name
- explain return and print with the chai machine
- say what a function gives back without return
- avoid the default list that remembers
:::

::: quiz
Q: def f(x): x + 1. What is f(4)?
A: None. The return is missing.
Q: What is the difference between a parameter and an argument?
A: The parameter is the name in the def line; the argument is the value you hand over in the call.
Q: Where does "return None, nothing found" belong when you search in a loop?
A: Behind the loop, not inside it.
Q: def f(a): a.append(1), and def g(a): a = a + [1]. Which one changes the caller's list?
A: f. The function g makes a new list and moves only its own label.
Q: Why is def f(x, seen=[]) dangerous?
A: The list is created only once and is shared by all calls.
:::
