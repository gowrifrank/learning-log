# Asking questions and answering nicely
> input() listens, f-strings speak.

::: story The order window
Meera programs a small order window. The screen asks: *What would you like?* A passenger types *chai*. *How many?* He types *3*. The screen says: *36 rupees please, thank you!*

The second passenger types *three*. The program falls over and dies.

"People!" says Pixel.

"No," says uncle Raju. "People are normal. A good stall is ready for people."
:::

## input(): a program that listens

```py
name = input("Your name? ")
print("Welcome,", name)
```

The program stops, waits, and when the person presses Enter, the typed text comes back and gets the label `name`.

::: key input() always gives a text
Even if the person types `3`, you get `"3"`, a string. To calculate, turn it into a number first.
:::

```py
glasses = input("How many glasses? ")        # the person types 3
print(glasses * 12)                          # a text, repeated twelve times!
print(int(glasses) * 12)
```
```out
How many glasses? 3
333333333333
36
```

`"3" * 12` repeats the text. Python does not complain, because you *wrote* something that makes sense. Remember Pixel: not what you mean, what you write.

## Several numbers on one line

Contest websites love lines like `4 7 1`. Two spells to know by heart:

```python
line = "4 7 1"                               # as if it came from input()
a, b, c = map(int, line.split())             # you know that there are three
print(a + b + c)
numbers = list(map(int, line.split()))       # any amount
print(numbers, max(numbers))
```
```out
12
[4, 7, 1] 7
```

*Read it aloud:* cut the line at the spaces, apply `int` to each piece, give the pieces names.

## f-strings: text with windows

Gluing with `+` and commas is tiring. Put an `f` in front of the quotes, and every pair of `{ }` becomes a window to your values:

```python
name, glasses, price = "Asha", 3, 12.5
print(f"{name} pays {glasses * price} rupees for {glasses} glasses.")
print(f"{glasses=}  {glasses * price=}")          # with = it also shows the name: great for finding mistakes
```
```out
Asha pays 37.5 rupees for 3 glasses.
glasses=3  glasses * price=37.5
```

## The mini-language after the colon

`{value:format}` decides how it looks:

```python
pi = 3.14159265
print(f"[{pi:.2f}]  [{1234567:,}]  [{0.256:.1%}]")
print(f"[{'chai':<8}] [{'chai':>8}] [{'chai':^8}] [{7:03d}]")
print(f"[{255:b}] [{255:x}] [{1500000:.2e}]")
```
```out
[3.14]  [1,234,567]  [25.6%]
[chai    ] [    chai] [  chai  ] [007]
[11111111] [ff] [1.50e+06]
```

| Format | Means |
|---|---|
| `:.2f` | 2 digits after the point |
| `:,` | commas between thousands |
| `:.1%` | as per cent |
| `:<8` `:>8` `:^8` | 8 wide; left, right, centre |
| `:03d` | 3 wide, filled with zeros |
| `:b` `:x` | binary, hexadecimal |

With widths you get tables:

```python
print(f"{'Item':<10}{'Price':>7}{'Sold':>6}")
print("-" * 23)
for item, price, sold in [("Chai", 12, 47), ("Coffee", 20, 9), ("Biscuit", 5, 120)]:
    print(f"{item:<10}{price:>7.2f}{sold:>6}")
```
```out
Item        Price  Sold
-----------------------
Chai        12.00    47
Coffee      20.00     9
Biscuit      5.00   120
```

## print has two secrets

```python
print("chai", "coffee", "milk", sep=" | ")       # what stands between
print("Train", end="...")                        # what comes at the end instead of a new line
print("arrived")
```
```out
chai | coffee | milk
Train...arrived
```

## Being ready for people

What if the passenger types *three*? `int("three")` ends the program with *ValueError*. The polite version (you learn `while` in chapter 8 and `try` in chapter 17; it is fine if you only read it now):

```py
while True:
    answer = input("How many glasses? ").strip()
    if answer.isdigit() and int(answer) > 0:
        glasses = int(answer)
        break
    print("Please type a number like 3.")
print(f"{glasses * 12} rupees please, thank you!")
```

::: warn Never trust input
Everything that comes from outside (people, files, the internet) can be empty, wrong, too long or evil. Check first, use later. And never put input into `eval()`: it would *run* whatever a stranger typed.
:::

::: try The ticket printer
Ask for a name, a destination, a distance in km and a price per km. Print a ticket with a frame of `*` signs, everything in neat columns, and the total with two digits after the point.
:::

::: fun Newer than f: t-strings
Since Python 3.14 there are also *template strings*: `t"Hello {name}"`. They look the same, but do not become a text at once. A library can look at the pieces first, for example to make dangerous input harmless. Libraries use them; you will rarely write one ([PEP 750](https://peps.python.org/pep-0750/)).
:::

::: can I can…
- read a number from a person and calculate with it
- read a line with several numbers
- show a price with two digits and a column with fixed width
- say why input must be checked
:::

::: quiz
Q: A person types 5. What is input() * 2?
A: "55": the text 5 repeated twice.
Q: How do you show 0.0712 as 7.1%?
A: f"{0.0712:.1%}"
Q: What does f"{x=}" print when x is 9?
A: x=9
Q: Read "10 20 30" into a list of numbers in one line.
A: list(map(int, "10 20 30".split()))
:::
