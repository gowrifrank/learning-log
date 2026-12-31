# Strings: beads on a thread
> Texts, positions that begin at zero, and the art of cutting.

::: story The train of letters
A goods train rolls through the station. On each wagon somebody painted a letter: P, L, A, T, F, O, R, M.

"Which letter is on wagon 1?" asks Meera.

"L," writes Pixel.

"No! P is the first."

"P is wagon **0**," says Pixel. "I do not count wagons. I count how many wagons you must *walk past*. For the first one: none."
:::

A **string** is a row of characters between quotes. Each character has a position, its **index**. It begins at 0.

```array
P L A T F O R M | 0 | first=0 last=7
```

```python
word = "PLATFORM"
print(word[0], word[3], word[7])
print(word[-1], word[-2])          # from the back: -1 is the last one
print(len(word))                   # how many characters
```
```out
P T M
M R
8
```

The last index is always `len(word) - 1`. Eight wagons, last index 7. If you ask for `word[8]`, Python says *IndexError: string index out of range*. You will see that message often. It nearly always means "one too far".

## Cutting: `[start:stop:step]`

A piece cut out like this is called a **slice**.

```python
print(word[0:4])       # from 0 up to, but NOT including, 4
print(word[4:])        # from 4 to the end
print(word[:4])        # from the beginning
print(word[-3:])       # the last three
print(word[::2])       # every second one
print(word[::-1])      # backwards!
```
```out
PLAT
FORM
PLAT
ORM
PAFR
MROFTALP
```

::: key The end is not included
`word[a:b]` gives exactly `b - a` characters. And `word[:4] + word[4:]` is the whole word again, nothing lost, nothing doubled. That is why the end is left out. Think of the numbers as standing *between* the letters, like couplings between wagons.
:::

Cutting never fails: `word[2:100]` simply stops at the end.

## Strings cannot be changed

```py
word[0] = "p"
```
```out
TypeError: 'str' object does not support item assignment
```

A string is **immutable**: carved in stone. You do not change it, you make a **new** one and move the label:

```python
word = "p" + word[1:]
print(word)
shout = "chai".upper()
print(shout, "chai")            # the old text is still there, unchanged
```
```out
pLATFORM
CHAI chai
```

::: warn The method that did nothing
`name.upper()` alone on a line does nothing useful. It makes a new string and throws it away. Write `name = name.upper()`.
:::

## The tools you will use every day

| Method | Does | Example → result |
|---|---|---|
| `.lower()` `.upper()` `.title()` | change the case | `"raju".title()` → `"Raju"` |
| `.strip()` | remove spaces at both ends | `"  tea "` → `"tea"` |
| `.replace(a, b)` | exchange | `"tea".replace("t", "s")` → `"sea"` |
| `.split()` | cut into a **list** of words | `"a b c"` → `["a", "b", "c"]` |
| `"-".join(list)` | glue a list together | → `"a-b-c"` |
| `.find(x)` | position of x, or −1 | `"chai".find("a")` → `2` |
| `.count(x)` | how often | `"banana".count("a")` → `3` |
| `.startswith(x)` `.endswith(x)` | yes or no | `"a.py".endswith(".py")` → `True` |
| `.isdigit()` `.isalpha()` `.isalnum()` | only digits? letters? both? | `"42".isdigit()` → `True` |

```python
order = "  2 masala chai,1 biscuit ,3 COFFEE "
for part in order.split(","):
    part = part.strip().lower()
    amount, *rest = part.split()
    print(int(amount), "x", " ".join(rest))
```
```out
2 x masala chai
1 x biscuit
3 x coffee
```

Messy text from a human became clean data in four lines. (The star in `*rest` means "all the others", see chapter 11.)

## Is it in there? Is it equal?

```python
print("cha" in "masala chai", "tea" not in "masala chai")
print("apple" < "banana", "Zebra" < "apple")     # compared like in a dictionary, but capitals come first
print(ord("a"), ord("A"), chr(98))               # each character has a number
print(chr(ord("c") + 1), ord("e") - ord("a"))
```
```out
True True
True True
97 65 b
d 4
```

`ord` and `chr` turn characters into numbers and back. `ord(c) - ord("a")` gives a = 0, b = 1, … z = 25: a famous trick, wait for chapter 42.

## Special characters

| Write | Means |
|---|---|
| `\n` | new line |
| `\t` | tab |
| `\"` | a quote inside quotes |
| `r"C:\new"` | raw: take the backslash as it is |
| `"""…"""` | text over many lines |

```python
print("Chai\t12\nCoffee\t20")
print("नमस्ते", len("नमस्ते"), "🚂", len("🚂"))
```
```out
Chai	12
Coffee	20
नमस्ते 6 🚂 1
```

The Hindi word looks like four signs, but Python counts code points: vowel signs and the virama are characters of their own. For names of people, never assume "one sign = one character".

::: job In the interview
**"Reverse a string."** `s[::-1]`. Then comes the real question: *"Now without slicing."* Two pointers, one from the left, one from the right, swapping on a list of characters (chapter 43). Know both.

**"Why is building a long string with `+=` in a loop bad?"** Strings cannot change, so each `+=` may copy everything again. Collect the pieces in a list, then `"".join(pieces)` once.
:::

::: can I can…
- say the first and the last index of a word with 8 letters
- predict `word[2:5]` and `word[::-1]`
- clean up a messy text with strip, lower and split
- explain "immutable"
:::

::: quiz
Q: s = "station". What is s[1], s[-1], s[1:4]?
A: "t", "n", "tat".
Q: How many characters does s[3:8] have, if s is long enough?
A: 5, because 8 − 3 = 5.
Q: How do you check whether a word is the same forwards and backwards?
A: word == word[::-1]
Q: name.strip() on a line of its own: what happens to name?
A: Nothing. The new string is thrown away. Write name = name.strip().
Q: What does "a,b,,c".split(",") give?
A: ["a", "b", "", "c"]: between two commas there is an empty text.
:::
