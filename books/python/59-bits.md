# Bits: switches instead of numbers
> Down at the very bottom, a computer knows only one thing: on or off.

::: story Eight light switches
At the back of the stall is a panel with eight switches: light, fan, radio, sign … Raju wants to write down every evening which ones were on. Bittu writes: "on, off, off, on, on, off, off, on". Every evening. Meera writes **one number**: 153.

"How can a number know which switches were on?" – "Each switch has a value: 1, 2, 4, 8, 16, 32, 64, 128. I add up the ones that are on. 128 + 16 + 8 + 1. There's only one way to get 153."
:::

| Switch value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|---|
| on? | **1** | 0 | 0 | **1** | **1** | 0 | 0 | **1** |

These are **binary numbers**: like ours, only that each place is worth double instead of ten times as much.

```python
print(bin(153), 0b10011001, int("10011001", 2), f"{153:08b}", (153).bit_length())
```
```out
0b10011001 153 153 10011001 8
```

## The six tools

| Sign | Name | Says 1 if … | Example (5 = 101, 3 = 011) |
|---|---|---|---|
| `a & b` | and | both are 1 | 001 = 1 |
| `a \| b` | or | at least one is 1 | 111 = 7 |
| `a ^ b` | xor, "either or" | the two **differ** | 110 = 6 |
| `~a` | not | it was 0 | −6 (explained below) |
| `a << k` | shift left | – | 5 << 1 = 10 (times 2ᵏ) |
| `a >> k` | shift right | – | 5 >> 1 = 2 (divided by 2ᵏ, rounded down) |

```python
s = 0b1010
k = 2
print(bool(s >> k & 1))            # is switch 2 on?
print(bin(s | 1 << k))             # switch it on
print(bin(s & ~(1 << 3)))          # switch 3 off
print(bin(s ^ 1 << k))             # flip it: on becomes off, off becomes on
```
```out
False
0b1110
0b10
0b1110
```

These four lines are all of "handling switches". The number `1 << k` is called a **mask**: a stencil with a single hole at place k.

::: warn Put brackets
`s & 1 == 0` doesn't mean what you think in many languages: C++ calculates `1 == 0` first. Python has a better order there, but `1 << k - 1` is still `1 << (k - 1)`, and `a & b + 1` is `a & (b + 1)`. Whoever writes brackets doesn't have to remember it.
:::

## XOR: the magic trick

Three facts are enough: `x ^ x = 0`, `x ^ 0 = x`, and the order doesn't matter. So **everything that appears twice disappears.**

*Every parcel number appears twice in the list, one appears only once. Which one?* Without a dictionary, without sorting, with a single number as memory:

```python
from functools import reduce
from operator import xor

print(reduce(xor, [4, 1, 2, 1, 2]))
print(reduce(xor, [3, 0, 1]) ^ reduce(xor, range(4)))          # numbers 0 to 3, which one is missing?
```
```out
4
2
```

And if **two** appear only once? XOR of all = a ^ b. Take any place where there's a 1: there a and b differ. Split all numbers by this place into two heaps. In each heap only one is left alone.

```python
def two_alone(nums):
    both = reduce(xor, nums)
    place = both & -both                                      # the lowest 1
    a = reduce(xor, (x for x in nums if x & place), 0)
    return sorted([a, a ^ both])

print(two_alone([1, 2, 1, 3, 2, 5]))
```
```out
[3, 5]
```

## Two spells with the lowest 1

| Spell | Does | Example 12 = 1100 |
|---|---|---|
| `x & (x − 1)` | deletes the lowest 1 | 1000 = 8 |
| `x & −x` | keeps only the lowest 1 | 0100 = 4 |

Why does the first one work? If you subtract 1, the lowest 1 becomes 0 and all zeros behind it become 1. Everything before stays the same. The "and" keeps only what's the same.

```python
def ones(x):
    n = 0
    while x: x &= x - 1; n += 1                               # one round per 1, not per place
    return n

print(ones(153), (153).bit_count(), bin(153).count("1"))
print([x for x in range(1, 70) if x & (x - 1) == 0])          # exactly one 1: powers of two
```
```out
4 4 4
[1, 2, 4, 8, 16, 32, 64]
```

## Negative numbers

In most languages a number has a fixed width, for example 32 places. −1 is stored as 32 ones. Then −x = "flip everything, plus 1". (Add 1 to 111…1, everything rolls over to 0: like a kilometre counter at 99999.)

**Python is different:** its whole numbers are as long as they need to be. It behaves as if there were endlessly many ones in front of a negative number. That's why `~5` is −6. If a problem says "32-bit", you have to cut yourself:

```python
print(~5, bin(-5 & 0xFFFFFFFF), -5 & 0xFFFFFFFF)

def add(a, b):                                                # adding without + (LeetCode 371)
    mask = 0xFFFFFFFF
    while b: a, b = (a ^ b) & mask, (a & b) << 1 & mask       # sum without carry, then the carry
    return a if a < 1 << 31 else a - (1 << 32)

print(add(5, 9), add(-7, 3))
```
```out
-6 0b11111111111111111111111111111011 4294967291
14 -4
```

## A number as a set

Here bits become really powerful. A set of up to about 20 things fits into **one** number: place k is on = thing k is in. All subsets are then simply all numbers from 0 to 2ⁿ − 1:

```python
items = ["ginger", "mint", "cardamom"]
for m in range(1 << len(items)):
    print(f"{m:03b}", [x for k, x in enumerate(items) if m >> k & 1])
```
```out
000 []
001 ['ginger']
010 ['mint']
011 ['ginger', 'mint']
100 ['cardamom']
101 ['ginger', 'cardamom']
110 ['mint', 'cardamom']
111 ['ginger', 'mint', 'cardamom']
```

| Set | Bits |
|---|---|
| A ∪ B | `A \| B` |
| A ∩ B | `A & B` |
| A without B | `A & ~B` |
| size | `A.bit_count()` |
| full set | `(1 << n) - 1` |
| all subsets of m | `s = m`, then `s = (s - 1) & m` until 0 |

A number can be a key in a dictionary and an index of a list. In chapter 67 this turns into "DP with bitmasks": *which towns have I already visited?* is then one number.

*Two words without a common letter, with the largest product of their lengths.* Each word becomes a 26-bit number, then comparing is a single step:

```python
def max_product(words):
    best = {}
    for w in words:
        m = 0
        for c in w: m |= 1 << ord(c) - 97
        best[m] = max(best.get(m, 0), len(w))
    return max((a * b for x, a in best.items() for y, b in best.items() if not x & y), default=0)

print(max_product(["abcw", "baz", "foo", "bar", "xtfn", "abcdef"]))
```
```out
16
```

## Where it's really used

- **File permissions** in Linux: `chmod 755` is three times three switches (read 4, write 2, run 1)
- **Network addresses:** the mask 255.255.255.0 says which part is the street and which the house number
- **Colours:** `0x76B900` = 118, 185, 0 in one number
- **Robots and cameras:** a motor reports 16 errors in one 16-bit number; a camera packs four 10-bit points into 5 bytes
- **Neural networks:** weights with 8 or 4 bits instead of 32 (quantisation): eight times less memory

```python
colour = 0x76B900
print(colour >> 16 & 255, colour >> 8 & 255, colour & 255, f"#{118 << 16 | 185 << 8 | 0:06X}")
```
```out
118 185 0 #76B900
```

::: job In the interview
Key words: **"without extra memory"**, **"appears twice except one"**, **"power of two"**, **"subsets with n ≤ 20"**.

| Problem | Idea |
|---|---|
| 136 Single Number | XOR of all |
| 260 Single Number III | split by a place that differs |
| 137 Single Number II | count the ones per place, mod 3 |
| 191 Number of 1 Bits | `x & (x − 1)` |
| 338 Counting Bits | `f[x] = f[x >> 1] + (x & 1)` |
| 190 Reverse Bits | take at the back, push in at the front |
| 268 Missing Number | XOR with 0 … n |
| 231 Power of Two | `x > 0 and x & (x − 1) == 0` |
| 371 Sum of Two Integers | xor + carry |
| 78 Subsets | count from 0 to 2ⁿ − 1 |
| 318 Maximum Product of Word Lengths | words as masks |
| 201 Bitwise AND of Numbers Range | the common beginning |
:::

::: can I can …
- [ ] turn 153 into binary and back on paper
- [ ] test, set, delete and flip a bit
- [ ] explain why XOR finds the lonely number
- [ ] say what `x & (x − 1)` and `x & −x` do
- [ ] write a set as a number
:::

::: quiz
Q: What's `13 & 6`? And `13 ^ 6`?
A: 1101 and 0110: both on only at 0100 = 4. Different at 1011 = 11.
Q: How do you find out whether a number is odd, with bits?
A: `x & 1`. The last place is the only odd value.
Q: Why does `x & (x − 1) == 0` alone not answer "power of two?" correctly?
A: Because of 0. 0 passes the test but isn't a power of two. So also `x > 0`.
Q: Every number appears three times, one only once. Why doesn't XOR help, and what does?
A: Three times x gives x again, nothing disappears. Count for each bit place how many numbers have a 1 there. The remainder when dividing by 3 is the bit of the lonely number.
:::
