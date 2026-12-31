# Loops inside loops
> The hour hand moves once while the minute hand goes all the way round.

::: story The station clock
Meera watches the big clock. The minute hand makes a whole round, and only then the hour hand moves one step. Then the minute hand starts all over again.

"A loop inside a loop," she says.

"And in one day the minute hand makes 24 × 60 steps," writes Pixel. "Remember the *times*. It will be important when you are fast."
:::

```python
for hour in range(2):
    for minute in range(3):
        print(f"{hour}:{minute:02d}", end="  ")
    print("| the hour is over")
```
```out
0:00  0:01  0:02  | the hour is over
1:00  1:01  1:02  | the hour is over
```

The inner loop runs **completely** for each single step of the outer loop. 2 × 3 = 6 times.

## Drawing with loops

Star patterns look childish. They train the one skill that matters here: finding the **relation between the row number and what happens in the row**. Always make this small table first:

| row | spaces | stars |
|---|---|---|
| 1 | 3 | 1 |
| 2 | 2 | 3 |
| 3 | 1 | 5 |
| 4 | 0 | 7 |
| **r** | **n − r** | **2r − 1** |

The last line of the table *is* the program:

```python
n = 4
for r in range(1, n + 1):
    print(" " * (n - r) + "*" * (2 * r - 1))
```
```out
   *
  ***
 *****
*******
```

More to try. Make the table first, then look:

```python
n = 4
for r in range(1, n + 1):                    # a staircase with numbers
    print(*range(1, r + 1))
print()
for r in range(n):                           # a frame: star at the edge, space inside
    print("".join("*" if r in (0, n - 1) or c in (0, n - 1) else " " for c in range(n)))
print()
for r in range(n):                           # a chess board: is row + column even?
    print("".join("■ " if (r + c) % 2 == 0 else "□ " for c in range(n)))
```
```out
1
1 2
1 2 3
1 2 3 4

****
*  *
*  *
****

■ □ ■ □
□ ■ □ ■
■ □ ■ □
□ ■ □ ■
```

(The short loop inside `join(...)` is called a comprehension, chapter 14.)

## Tables: rows and columns

A list of lists is a table. `table[r][c]` = row r, column c. Rows first, always.

```python
seats = [["A", "-", "B"],
         ["-", "-", "C"]]
free = 0
for r in range(len(seats)):                  # down
    for c in range(len(seats[0])):           # across
        if seats[r][c] == "-":
            free += 1
            print("free seat at row", r, "column", c)
print("free:", free)
```
```out
free seat at row 0 column 1
free seat at row 1 column 0
free seat at row 1 column 1
free: 3
```

## Every pair once

"Which two customers paid 50 rupees together?" You must try pairs. The trick is that the inner loop starts **after** the outer one, so nobody is paired with themselves and no pair comes twice:

```python
paid = [20, 35, 10, 30, 15]
tries = 0
for i in range(len(paid)):
    for j in range(i + 1, len(paid)):        # only partners to the right of i
        tries += 1
        if paid[i] + paid[j] == 50:
            print(paid[i], "+", paid[j])
print("pairs tried:", tries)
```
```out
20 + 30
35 + 15
pairs tried: 10
```

5 people make 5 × 4 / 2 = 10 pairs. Written as a formula:

```formula
pairs = n · (n − 1) / 2
```

## The price of a loop in a loop

| People n | Pairs | At 10 million pairs per second |
|---|---|---|
| 10 | 45 | nothing |
| 1,000 | 499,500 | 0.05 s |
| 100,000 | 5 billion | 8 minutes |
| 1,000,000 | 500 billion | 14 hours |

Ten times more people, a **hundred** times more work. This is the moment when algorithms become interesting: in chapter 42 you solve the same question with one loop and one million people take less than a second.

::: warn break leaves only one loop
`break` in the inner loop does not stop the outer one. Put the two loops into a function and `return`, that leaves both at once.
:::

```python
def first_pair(paid, target):
    for i in range(len(paid)):
        for j in range(i + 1, len(paid)):
            if paid[i] + paid[j] == target:
                return i, j                  # out of both loops
    return None

print(first_pair(paid, 45), first_pair(paid, 1000))
```
```out
(1, 2) None
```

::: try Three drawings and a table
1. A triangle standing on its tip.
2. A diamond (two triangles).
3. A frame with a cross in it: when is `r == c`? When is `r + c == n - 1`?
4. The multiplication table from 1 to 10 in neat columns (`{r * c:4}`).
:::

::: can I can…
- say how often the inner line runs in total
- make a row table and turn it into a program
- walk through a table of rows and columns
- visit every pair exactly once
:::

::: quiz
Q: The outer loop has 5 rounds, the inner one 4. How often does the inner line run?
A: 20 times.
Q: In a pattern the rows have 2, 4, 6, 8 stars. What is the formula for row r, counted from 1?
A: 2 · r
Q: Why does the inner loop start at i + 1 when you look at pairs?
A: So that no element is paired with itself and no pair is seen twice.
Q: How many pairs do 100 people make?
A: 100 · 99 / 2 = 4,950.
Q: You double n. What happens to the work of a loop in a loop?
A: It becomes about four times as much.
:::
