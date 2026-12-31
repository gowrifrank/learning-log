# Maths for programmers: only what you really need
> Remainders, prime numbers, counting. No fear: it's only cutting up and tidying up.

::: story The tiles in the stall
The floor behind the stall is 84 × 36 centimetres. Raju wants square tiles, as large as possible, without cutting. Bittu tries 35, 34, 33 … Meera takes the string: "36 fits into 84 two times, 12 are left. 12 fits into 36 exactly. So **12**." Two steps.

"Who came up with that?" – "Euclid. 2,300 years ago. It's one of the oldest algorithms in the world, and nobody has found a simpler one."
:::

```python
def gcd(a, b):
    while b: a, b = b, a % b                      # the remainder becomes the next small one
    return a

import math
print(gcd(84, 36), math.gcd(84, 36), math.lcm(4, 6), math.lcm(12, 18))
```
```out
12 12 12 36
```

**gcd** = the largest number that divides both. **lcm** = the smallest number both fit into (after how many days do two shifts of 4 and 6 days start together again? 12). And `lcm = a · b / gcd`.

It takes O(log) steps: after two rounds the number is at least halved.

## Remainders: the clock

It's 10 o'clock. In 27 hours? (10 + 27) % 24 = 13. Calculating "modulo" means: only the hand of the clock counts, not how many rounds it has turned.

- `(a + b) % m = ((a % m) + (b % m)) % m`, the same for minus and times
- **not** for dividing!
- `-7 % 3` is **2** in Python, but −1 in C++ and Java. A favourite trap.

LeetCode loves the sentence "return the answer modulo 10⁹ + 7". This only keeps the numbers small: take the remainder after **every** step.

## High powers in a few steps

*3 to the power of 1,000,000.* Multiply a million times? No: 3⁸ = ((3²)²)². Three steps instead of seven. Square again and again, and multiply in where the exponent has a 1 in binary:

```python
def power(x, n, m=None):
    out = 1
    while n:
        if n & 1: out = out * x if m is None else out * x % m
        x = x * x if m is None else x * x % m
        n >>= 1
    return out

print(power(3, 13), 3 ** 13, power(3, 10**6, 10**9 + 7), pow(3, 10**6, 10**9 + 7))
```
```out
1594323 1594323 64935414 64935414
```

20 rounds instead of a million. `pow(x, n, m)` is built into Python. The same trick works with matrices, and then it calculates the 1,000,000th Fibonacci number or 1,000 steps of a robot in one go.

Dividing modulo a prime number works too: "divide by a" = "multiply by the number that gives 1 together with a". `pow(a, -1, m)` finds it:

```python
m = 10**9 + 7
half = pow(2, -1, m)
print(half, half * 2 % m, 10 * half % m)
```
```out
500000004 1 5
```

## Prime numbers

A prime number has exactly two divisors: 1 and itself. Is n prime? You only have to test up to **√n**. If n = a · b, then one of the two is at most √n.

All primes up to n: the **sieve** of Eratosthenes. Write down all the numbers. Take the first one that isn't crossed out, cross out its multiples. Next.

```python
def primes(n):
    ok = bytearray([1]) * (n + 1); ok[0:2] = b"\0\0"
    for p in range(2, math.isqrt(n) + 1):
        if ok[p]: ok[p * p::p] = bytes(len(range(p * p, n + 1, p)))      # start at p²: smaller ones are already out
    return [i for i, x in enumerate(ok) if x]

print(primes(50)); print(len(primes(1_000_000)))
```
```out
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
78498
```

```python
def factors(n):
    out, p = [], 2
    while p * p <= n:
        while n % p == 0: out.append(p); n //= p
        p += 1
    return out + ([n] if n > 1 else [])                                  # what's left is itself prime

print(factors(360), factors(97), factors(2**32 + 1))
```
```out
[2, 2, 2, 3, 3, 5] [97] [641, 6700417]
```

::: fun Why your bank is safe
Multiplying two prime numbers with 300 digits each: far less than a millisecond. Finding the two again from the result: with all the computers of the world and today's methods not in a human lifetime. RSA encryption rests on this one difference.
:::

## Counting without counting

| Question | Formula | Example |
|---|---|---|
| orders of n things | n! | 3 people: 6 |
| k of n, order counts | n! / (n−k)! | podium with 8 runners: 336 |
| k of n, order doesn't matter | n! / (k! · (n−k)!) = "n over k" | 3 of 8 toppings: 56 |
| each one yes or no | 2ⁿ | 8 toppings: 256 |
| pairs out of n | n(n−1)/2 | 10 people shake hands: 45 |

```python
print(math.factorial(3), math.perm(8, 3), math.comb(8, 3), 2 ** 8, math.comb(10, 2))

def paths(rows, cols):                            # how many ways from top left to bottom right, only right and down?
    return math.comb(rows + cols - 2, rows - 1)   # rows + cols − 2 steps; which of them go down?

print(paths(3, 7))
```
```out
6 336 56 256 45
28
```

"n over k" also stands in **Pascal's triangle**: every number is the sum of the two above it.

```python
row = [1]
for _ in range(6): print(f"{' '.join(map(str, row)):^30}"); row = [1] + [a + b for a, b in zip(row, row[1:])] + [1]
```
```out
              1
             1 1
            1 2 1
           1 3 3 1
          1 4 6 4 1
        1 5 10 10 5 1
```

## The sum from 1 to n

Little Gauss is said to have been told to add up 1 to 100. He wrote the numbers in pairs: 1 + 100, 2 + 99, … 50 pairs, 101 each: 5,050. So **n(n + 1)/2**. You need this constantly: a double loop with `j < i` runs n(n−1)/2 times, and that's why it's O(n²).

And 1 + 2 + 4 + … + 2ᵏ = 2ᵏ⁺¹ − 1: the last one is as large as all the others together, plus 1. That's why a growing list is O(1) per append on average (chapter 40).

## Geometry in three lines

For robots, games and maps. The most important tool is the **cross product**: is C to the left or to the right of the arrow from A to B?

```python
def turn(a, b, c):
    x = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return "left" if x > 0 else "right" if x < 0 else "straight on"

print(turn((0, 0), (4, 0), (4, 3)), turn((0, 0), (4, 0), (4, -3)), turn((0, 0), (4, 0), (8, 0)))

def area(p):                                                             # any shape, corners in order
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]))) / 2

print(area([(0, 0), (4, 0), (4, 3), (0, 3)]), math.dist((0, 0), (3, 4)))
```
```out
left right straight on
12.0 5.0
```

::: tip Avoid decimals
Comparing distances? Compare the **squares**: `dx*dx + dy*dy <= r*r`. No root, no rounding, exact with whole numbers. (Chapter 4: 0.1 + 0.2 isn't 0.3.)
:::

## Chance, fairly drawn

*Numbers stream past, you don't know how many. Pick one so that each has the same chance.* Take the first one. Swap it for the 2nd with chance 1/2, for the 3rd with 1/3, for the i-th with 1/i. This is called *reservoir sampling*:

```python
import random
from collections import Counter
random.seed(4)

def pick(stream):
    for i, x in enumerate(stream, 1):
        if random.randrange(i) == 0: keep = x
    return keep

print(sorted(Counter(pick("ABCD") for _ in range(40_000)).items()))
```
```out
[('A', 10047), ('B', 9886), ('C', 9994), ('D', 10073)]
```

Shuffling fairly (Fisher–Yates): from the back to the front, swap each place with a random one **up to and including itself**. That's exactly what `random.shuffle` does.

::: job In the interview
Not much maths is asked, but almost always one of these things: remainder, gcd, power, sieve, counting.

| Problem | Idea |
|---|---|
| 50 Pow(x, n) | square and halve |
| 204 Count Primes | sieve |
| 62 Unique Paths | n over k (or DP) |
| 118 Pascal's Triangle | sum of the two above |
| 172 Factorial Trailing Zeroes | count the fives |
| 202 Happy Number | circle: hare and tortoise |
| 7 / 9 Reverse Integer, Palindrome Number | `% 10` and `// 10` |
| 48 Rotate Image | mirror at the diagonal, then left–right |
| 149 Max Points on a Line | slope as a shortened fraction (gcd) |
| 384 Shuffle an Array | Fisher–Yates |
| 398 / 382 Random Pick | reservoir |
| 1979 Find GCD of Array | gcd of min and max |
:::

::: can I can …
- [ ] calculate the gcd of 84 and 36 on paper
- [ ] explain why x¹⁰⁰⁰ only takes about 10 squarings
- [ ] build a sieve and say why you may stop at √n
- [ ] say when n!, when "n over k" and when 2ⁿ is the answer
:::

::: quiz
Q: How many zeros are there at the end of 100!?
A: Each zero needs a 2 and a 5; there are plenty of twos. Fives: 100/5 = 20, plus 100/25 = 4 → 24.
Q: Three lights blink every 4, 6 and 10 seconds. When do they all blink together again?
A: After the lcm: lcm(4, 6) = 12, lcm(12, 10) = 60 seconds.
Q: Why does the sieve start crossing out at p² and not at 2p?
A: 2p, 3p, … (p−1)p have a smaller prime divisor and were crossed out long ago.
Q: `(a / b) % m` with large numbers: why not calculate `(a % m) / (b % m)`?
A: Dividing isn't allowed with remainders. Multiply by the inverse instead: `a * pow(b, -1, m) % m` (if m is prime and doesn't divide b).
:::
