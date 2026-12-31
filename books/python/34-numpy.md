# NumPy: the boss and the bricks
> One order for a million numbers.

::: story The boss and the bricks
A thousand bricks must be painted. The Python way: the boss goes to the first brick. "Are you a brick? Yes. What colour? Red. Good, paint it." Then to the second one. "Are *you* a brick?"

The NumPy way: all bricks lie in a row, all are bricks, that is guaranteed. The boss says **once**: "Paint them red." And goes for a chai.
:::

A NumPy **array** is a block of equal numbers, side by side in memory. The type is known, so nobody has to ask.

```python
import numpy as np
a = np.array([12, 15, 20])
print(a * 2, a + 1, a > 12, a.sum(), a.mean().round(2))
print(np.arange(0, 10, 3), np.linspace(0, 1, 5), np.zeros((2, 3)).shape)
print(a.dtype, a.shape, np.array([1, 2.5]).dtype)
```
```out
[24 30 40] [13 16 21] [False  True  True] 47 15.67
[0 3 6 9] [0.   0.25 0.5  0.75 1.  ] (2, 3)
int64 (3,) float64
```

There is no loop. `a * 2` means *each one times two*. One order for the whole row instead of a loop: that's called **vectorising**. (A list would do something else: `[12, 15] * 2` is the list twice.)

## Picking and choosing

```python
m = np.arange(12).reshape(3, 4)               # 3 rows, 4 columns
print(m)
print(m[1, 2], m[1], m[:, 0])                 # one number, one row, one column
print(m[:2, 1:3].tolist(), m[-1, ::-1])
print(m[m % 2 == 0])                          # a mask: only where it is true
print(m[[0, 2], [3, 1]])                      # the pairs (0,3) and (2,1)
```
```out
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
6 [4 5 6 7] [0 4 8]
[[1, 2], [5, 6]] [11 10  9  8]
[ 0  2  4  6  8 10]
[3 9]
```

## Along which axis?

```python
sales = np.array([[10, 20, 30],               # Monday:  chai, milk, soda
                  [40, 50, 60]])              # Tuesday
print(sales.sum(), sales.sum(axis=0), sales.sum(axis=1))
print(sales.argmax(axis=1), sales.max(axis=0))
```
```out
210 [50 70 90] [ 60 150]
[2 2] [40 50 60]
```

::: key Remember axis like this
The axis that you name is the one that **disappears**. Shape `(2, 3)`, `axis=0` → the 2 goes, 3 numbers remain. `axis=1` → the 3 goes, 2 numbers remain.
:::

## Broadcasting: different shapes, one sum

```python
print(sales * np.array([12, 15, 20]))         # one price per column
print(sales - sales.mean(axis=1, keepdims=True))   # each row minus its own mean
x = np.array([0, 3, 7])
print(np.abs(x[:, None] - x[None, :]))        # every distance to every other one
```
```out
[[ 120  300  600]
 [ 480  750 1200]]
[[-10.   0.  10.]
 [-10.   0.  10.]]
[[0 3 7]
 [3 0 4]
 [7 4 0]]
```

The rule: lay the shapes on top of each other **from the right**. Two sizes fit if they are equal or if one of them is 1 (or missing). The 1 is stretched.

| Shapes | Result |
|---|---|
| `(2, 3)` and `(3,)` | `(2, 3)` |
| `(2, 3)` and `(2, 1)` | `(2, 3)` |
| `(3, 1)` and `(1, 3)` | `(3, 3)` |
| `(2, 3)` and `(2,)` | error: 3 and 2 do not fit |

If you really understand broadcasting, you can read most PyTorch code.

## View or copy?

```python
row = m[0]                    # a view: a window onto the same bricks
row[0] = 99
print(m[0, 0])
safe = m[0].copy(); safe[0] = 0
print(m[0, 0], m[m > 5].base is None)         # a mask always makes a copy
```
```out
99
99 True
```

Slices are windows, not copies. That is why they are so fast, and why so many beginners are surprised.

## Three traps

```python
small = np.array([200, 100], dtype=np.uint8)              # 0 to 255 only
print(small + small)                                       # runs over, silently!
print(0.1 + 0.2 == 0.3, np.isclose(0.1 + 0.2, 0.3))
g = np.array([1.0, np.nan, 3.0])
print(g.mean(), np.nanmean(g), (g == np.nan).any(), np.isnan(g).any())
```
```out
[144 200]
False True
nan 2.0 False True
```

1. **Overflow.** Python's own ints grow without limit. NumPy's have a fixed size. Pictures are `uint8`: turn them into `float32` or `int32` before you calculate.
2. **Never compare decimals with `==`.** Use `np.isclose`, `np.allclose`.
3. **`nan`** (not a number) infects every sum, and is not even equal to itself.

## The most used tools

| Want | Write |
|---|---|
| if … else for all | `np.where(a > 0, a, 0)`, `np.clip(a, 0, 255)` |
| sort; the order of sorting | `np.sort(a)`, `np.argsort(a)` |
| different values, how often | `np.unique(a, return_counts=True)` |
| put together | `np.concatenate`, `np.stack` |
| turn, change shape | `a.T`, `a.reshape(2, -1)` (−1 = work it out yourself) |
| matrix times matrix | `A @ B` |
| solve equations | `np.linalg.solve(A, b)` |
| chance | `rng = np.random.default_rng(0)`; `rng.normal(size=(3, 3))` |
| write a sum like a formula | `np.einsum("ij,j->i", A, x)` |

```python
rng = np.random.default_rng(1)
points = rng.random((1000, 2))                             # 1000 points in a square
inside = (points ** 2).sum(axis=1) < 1                     # in the quarter circle?
print("pi is about", 4 * inside.mean())
A = np.array([[2, 1], [1, 3]]); b = np.array([8, 13])
print(np.linalg.solve(A, b))                               # 2x + y = 8, x + 3y = 13
```
```out
pi is about 3.148
[2.2 3.6]
```

## Memory order: walk along the shelf

In memory the rows lie one behind the other. Walking along a row = the next brick lies right beside. Walking down a column = jump a whole row each time.

```out
4000 x 4000 numbers, sum row by row          10 ms
the same, column by column                   37 ms
```

Same numbers, same sum. Only the order is different.

::: warn The loop in disguise
`for i in range(len(a)): a[i] = a[i] * 2` over a NumPy array is **slower** than over a list: each number must be wrapped into a parcel and unwrapped again. If you write a `for` over an array, stop and look for the way without it.
:::

::: job In the interview
Popular for robotics and machine learning: *"Compute all distances between two sets of points, without a loop."* `d = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=-1)`. Say the shapes aloud: (n, 1, 3) minus (1, m, 3) gives (n, m, 3), and the last axis disappears.
:::

::: can I can…
- calculate with whole arrays instead of loops
- say which axis disappears
- lay two shapes on top of each other and tell the result
- name the three traps
:::

::: quiz
Q: a has the shape (5, 3). What is the shape of a.mean(axis=0)?
A: (3,): the 5 disappears.
Q: Do the shapes (4, 1) and (3,) fit? What comes out?
A: Yes: (4, 3).
Q: You change b = a[2:5] and a changes too. Why?
A: A slice is a view onto the same memory. Use .copy().
Q: uint8: 250 + 10 = ?
A: 4. It runs over 255 and starts again at 0.
Q: How do you check whether a number is nan?
A: np.isnan(x). x == nan is always False.
:::
