# Numbers: the calculator that never sleeps
> Whole numbers, numbers with a point, and the two operators that solve half of all puzzles.

::: story Sharing the biscuits
There are 23 biscuits left and 4 tired porters. Uncle Raju deals them out: one, one, one, one, and again. In the end every porter has 5 biscuits, and 3 are left in the tin.

"Five each, three left over," says Meera. "Two answers from one division."

"I have an operator for each of them," writes Pixel.
:::

## The seven operators

```python
print(23 + 4, 23 - 4, 23 * 4)
print(23 / 4)       # exact division: always a number with a point
print(23 // 4)      # how many WHOLE times does 4 fit?
print(23 % 4)       # what is LEFT OVER?
print(2 ** 10)      # 2 multiplied by itself ten times
```
```out
27 19 92
5.75
5
3
1024
```

| Operator | Name | In the story |
|---|---|---|
| `//` | floor division | biscuits for each porter |
| `%` | modulo (remainder) | biscuits left in the tin |
| `**` | power | doubling again and again |

## `%` and `//` are your best friends

They look boring and appear in hundreds of problems:

| Question | Code |
|---|---|
| Is n even? | `n % 2 == 0` |
| Can n be divided by 5? | `n % 5 == 0` |
| The last digit of n | `n % 10` |
| n without its last digit | `n // 10` |
| Minutes and seconds | `t // 60`, `t % 60` |
| Go round in a circle (after 11 comes 0) | `(hour + 1) % 12` |

```python
seconds = 3785
print("hours  ", seconds // 3600)
print("minutes", seconds % 3600 // 60)
print("seconds", seconds % 60)

number = 472                         # take a number apart, digit by digit
print(number % 10, number // 10 % 10, number // 100)
```
```out
hours   1
minutes 3
seconds 5
2 7 4
```

## Who goes first?

As at school: brackets, then powers, then `* / // %`, then `+ -`. From left to right.

```python
print(2 + 3 * 4)
print((2 + 3) * 4)
print(-7 // 2, -7 % 2)       # careful: floor means DOWN, not "towards zero"
```
```out
14
20
-4 1
```

`-7 // 2` is −4, because floor goes *down* the number line. Many languages (C++, Java) say −3 here. Python's choice has a nice side: `x % n` is never negative when n is positive.

## int and float

| | `int` (integer) | `float` |
|---|---|---|
| Example | `47` | `12.5` |
| Size | as long as you like | about 16 digits |
| Exact? | **always** | **almost** |

```python
print(2 ** 200)               # an int may have as many digits as it wants
print(0.1 + 0.2)              # ...and this is not a bug
print(0.1 + 0.2 == 0.3)
```
```out
1606938044258990275541962092341162602522202993782792835301376
0.30000000000000004
False
```

::: story Why 0.1 is difficult
Try to write ⅓ as a decimal number: 0.333333… You must stop somewhere, and what you wrote is a tiny bit wrong. The computer counts in twos, not in tens. In twos, 0.1 is such an endless number. So it stops after 53 binary digits, and a tiny error stays.
:::

Three ways to live with it:

```python
import math
from decimal import Decimal

print(math.isclose(0.1 + 0.2, 0.3))      # 1. ask "nearly equal?" instead of ==
paise = 1010 + 2020                      # 2. count money in paise, as whole numbers
print(paise / 100, "rupees")
print(Decimal("0.1") + Decimal("0.2"))   # 3. exact decimal numbers for bookkeeping
```
```out
True
30.3 rupees
0.3
```

::: warn Never compare floats with ==
Robots, banks and games have failed because of it. Use `math.isclose(a, b)` or `abs(a - b) < 0.000001`.
:::

## Turning things into numbers

```python
print(int("42") + 1, float("3.5") * 2)
print(int(7.99))             # cuts, does not round
print(round(7.99), round(3.14159, 2))
print(round(2.5), round(3.5))    # a surprise: halves go to the EVEN neighbour
print(1_000_000, 1e6, 0b101, 0xFF)   # other ways to write numbers
```
```out
43 7.0
7
8 3.14
2 4
1000000 1000000.0 5 255
```

Rounding halves always up would make long sums a little too large. "To the even one" is fair on average.

## The small tools

```python
print(abs(-5), min(4, 9, 2), max(4, 9, 2), sum([4, 9, 2]))
print(divmod(23, 4))                       # // and % in one go
print(math.sqrt(81), math.isqrt(80), math.pi)
print(math.ceil(23 / 4), math.gcd(12, 18), math.inf > 10**100)
```
```out
5 2 9 15
(5, 3)
9.0 8 3.141592653589793
6 6 True
```

`math.ceil` rounds up: 23 porters in taxis of 4 need 6 taxis. A trick without `math`: `(23 + 4 - 1) // 4`. You will meet it in many solutions.

::: try The change machine
A glass costs 12 rupees, the customer pays with 50. Print how many 20-, 10-, 5-, 2- and 1-rupee pieces he gets back. Use only `//` and `%`. Then change the price and see if it still works.
:::

::: job In the interview
**"How big can an int get in Python?"** As big as the memory allows. In C++ or Java, an int has 32 or 64 bits and runs over. That is why some problems say "the answer must fit in 32 bits": Python will not warn you, you must check yourself. NumPy numbers *do* have a fixed size and *do* run over (chapter 34).
:::

::: can I can…
- say what `//` and `%` give for 23 and 4, without a computer
- take a number apart into digits
- explain why 0.1 + 0.2 is not exactly 0.3
- turn a text into a number and round it
:::

::: quiz
Q: What is 17 % 5, and 17 // 5?
A: 2 and 3.
Q: Now it is 10 o'clock on a 12-hour clock. Which line gives the hour in 5 hours?
A: (10 + 5) % 12 gives 3.
Q: What does int(9.99) give?
A: 9. int cuts off everything after the point.
Q: You add up 1,000 prices like 0.10 and compare with 100.0. What can go wrong?
A: The tiny errors add up, so == may be False. Count in paise, use Decimal, or compare with math.isclose.
Q: 50 people, 8 per table. How many tables, with one formula and without math?
A: (50 + 8 − 1) // 8 = 7.
:::
