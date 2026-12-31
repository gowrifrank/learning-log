# Variables: names for things
> A label on a jar. That is the whole secret.

::: story The labels
There are eleven identical tins on uncle Raju's shelf. Only uncle Raju knows which one is sugar. When he was ill, Bittu put salt into forty glasses of chai.

Next day Meera writes labels: SUGAR, SALT, TEA, CARDAMOM.

"A tin without a label," she says, "is a trap."
:::

A **variable** is a label for a value in memory. You make one with `=`.

```python
stall = "Raju Chai"
glasses_sold = 47
price = 12
print(stall, "sold", glasses_sold, "glasses")
print("Earned:", glasses_sold * price)
```
```out
Raju Chai sold 47 glasses
Earned: 564
```

*Read it aloud, from right to left:* "take 47, and stick the label `glasses_sold` on it."

```svg
<svg viewBox="0 0 640 130" width="600" xmlns="http://www.w3.org/2000/svg" fill="none">
<g font-size="17" font-weight="700" text-anchor="middle">
<rect x="60" y="20" width="150" height="34" rx="6" fill="#20281d" stroke="#76b900" stroke-width="2"/><text x="135" y="43" fill="#b6e34b">glasses_sold</text>
<rect x="60" y="76" width="150" height="34" rx="6" fill="#20281d" stroke="#76b900" stroke-width="2"/><text x="135" y="99" fill="#b6e34b">price</text>
<path d="M214 37h176m-10-6 10 6-10 6M214 93h176m-10-6 10 6-10 6" stroke="#38d5e8" stroke-width="2.4"/>
<circle cx="425" cy="37" r="24" fill="#132a30" stroke="#38d5e8" stroke-width="2"/><text x="425" y="43" fill="#fff">47</text>
<circle cx="425" cy="93" r="24" fill="#132a30" stroke="#38d5e8" stroke-width="2"/><text x="425" y="99" fill="#fff">12</text></g>
<g font-size="13" fill="#9fab99"><text x="470" y="42">the values live in memory;</text><text x="470" y="98">the names point at them</text></g></svg>
```

## Labels can move

```python
cups = 5
print(cups)
cups = 8            # the label moves to another value; the 5 is forgotten
print(cups)
cups = cups + 2     # first the right side: 8 + 2. Then the label moves to 10
print(cups)
```
```out
5
8
10
```

`cups = cups + 2` is nonsense in a maths lesson. In Python it is the most common line of all: **new value = old value + something**. It has a short form:

| Long | Short | Say |
|---|---|---|
| `cups = cups + 2` | `cups += 2` | 2 more |
| `cups = cups - 1` | `cups -= 1` | 1 less |
| `cups = cups * 3` | `cups *= 3` | three times as many |

## Be Pixel: the trace table

When a program confuses you, play the computer. One row per line, and write down what each label points at:

```python
a = 3
b = a
a = 10
print(a, b)
```
```out
10 3
```

| Line | a | b |
|---|---|---|
| `a = 3` | 3 | |
| `b = a` | 3 | 3 |
| `a = 10` | 10 | **3** |

`b = a` did not tie b to a for ever. It stuck a second label on the value 3. When a moved on, b stayed. **This little table solves half of all beginner problems.** Use it for the next ten chapters.

## Swapping two values

Two glasses, chai in one and milk in the other. How do you swap them? You need a third glass. In Python you do not:

```python
left, right = "chai", "milk"
left, right = right, left        # the right side is read first, completely
print(left, right)
```
```out
milk chai
```

## Good names

| Rule (Python insists) | Good habit (people insist) |
|---|---|
| letters, digits and `_` only | small letters, words joined by `_`: `glasses_sold` |
| must not start with a digit | say what it *is*: `price`, not `p` or `x2` |
| no spaces | say the unit when it matters: `wait_seconds` |
| not one of Python's own words (`if`, `for`, `class`, …) | constants in capitals: `MAX_GLASSES = 60` |

::: warn Do not steal Python's tools
`list = 3`, `sum = 10`, `max = 7`, `str = "x"` are allowed, and they break the tools with the same name for the rest of your program. Afterwards `max(4, 9)` gives *TypeError: 'int' object is not callable*. Call it `total`, `largest`, `names`.
:::

## Every value has a type

```python
print(type(47), type(12.5), type("Raju"), type(True))
print(12 + 12)
print("12" + "12")
```
```out
<class 'int'> <class 'float'> <class 'str'> <class 'bool'>
24
1212
```

| Type | Name | Example | Chapter |
|---|---|---|---|
| `int` | whole number | `47` | 4 |
| `float` | number with a point | `12.5` | 4 |
| `str` | text ("string") | `"Raju"` | 5 |
| `bool` | yes or no | `True` | 7 |

`12` is a number: you can calculate with it. `"12"` is a picture of a number: two characters. `+` adds numbers but *glues* texts. Look at the last two lines of the output until this is clear.

The type belongs to the **value**, not to the label. The same label may point to a number now and to a text later. Python allows it. Your readers will not thank you for it.

::: job In the interview
**"What does `b = a` copy?"** Nothing. It gives the same value a second name. For numbers and texts you never notice, because they cannot change. For lists you will notice, painfully (chapter 10).
:::

::: can I can…
- explain a variable with a label on a tin
- draw a trace table for five lines
- swap two values in one line
- say why `"12" + "12"` is not 24
:::

::: quiz
Q: x = 4, then x = x * x, then x = x - 1. What is x?
A: 15. First 4·4 = 16, then 16 − 1.
Q: a = 1, b = a, b = b + 1. What are a and b?
A: a is 1, b is 2. Moving the label b does not touch a.
Q: Which names are not allowed: train_2, 2nd_train, my train, _train?
A: 2nd_train (starts with a digit) and my train (has a space).
Q: Why is `sum = 10` a bad idea?
A: sum is one of Python's own tools. After this line the name points at 10 and the tool can no longer be called.
:::
