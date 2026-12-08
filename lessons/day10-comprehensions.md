# 📘 Day 10: List Comprehensions ✂️
A **comprehension** builds a new list in **one line**. It is the same ACCUMULATOR / FILTER loop you already write, just shorter.

> ⚠️ Only use **made-up data** in exercises (this repo is public).

---

## 1. From a loop to one line
```python
squares = []
for n in [1, 2, 3, 4]:
    squares.append(n * n)
print(squares)                  # [1, 4, 9, 16]
```
The same thing as a comprehension:
```python
squares = [n * n for n in [1, 2, 3, 4]]
print(squares)                  # [1, 4, 9, 16]
```
Read it as: **"give me `n * n`, for each `n` in the list"**.
```
[  what to put in the list   for  item  in  where it comes from  ]
```
- The result is always a **new list**. The original is untouched.
- Square brackets `[ ]` around the whole thing.

## 2. Adding a filter: `if` goes at the END
```python
nums = [3, 8, 5, 12, 7, 10]
evens = [n for n in nums if n % 2 == 0]
print(evens)                    # [8, 12, 10]
```
Read it as: **"give me `n`, for each `n` in `nums`, but only if `n` is even"**. This is your FILTER pattern (like LeetCode 2149 and 2161) in one line.

## 3. Change AND filter
```python
words = ["sun", "moon", "star", "sky", "comet"]
big = [w.upper() for w in words if len(w) > 3]
print(big)                      # ['MOON', 'STAR', 'COMET']
```
The `if` decides **which** items come in. The first part decides **what** goes into the list.

## 4. `if / else` goes at the FRONT ⚠️
When you want **every** item to appear but change it depending on a check, the `if/else` moves to the **front**:
```python
nums = [1, 2, 3, 4, 5]
labels = ["even" if n % 2 == 0 else "odd" for n in nums]
print(labels)                   # ['odd', 'even', 'odd', 'even', 'odd']
```
```python
[n for n in nums if n > 2]            # ✅ filter: if at the END, no else allowed
[n for n in nums if n > 2 else 0]     # ❌ SyntaxError
["big" if n > 2 else "small" for n in nums]   # ✅ if/else at the FRONT
```
| You want to... | Put the `if` |
|---|---|
| **drop** some items | at the end: `[x for x in a if cond]` |
| **change** every item two ways | at the front: `[A if cond else B for x in a]` |

## 5. Dictionary and set comprehensions
Same idea with `{ }`:
```python
words = ["red", "green", "blue"]
lengths = {w: len(w) for w in words}       # {'red': 3, 'green': 5, 'blue': 4}
remainders = {n % 3 for n in [1, 2, 3, 4, 5, 6]}   # {0, 1, 2} (a set: no duplicates)
```
- `{key: value for ...}` makes a **dictionary**.
- `{value for ...}` (no colon) makes a **set**.

## 6. Already seen in LeetCode
```python
# 1431 Kids With the Greatest Number of Candies
return [c + extraCandies >= biggest for c in candies]
```
A comparison gives `True` / `False` by itself, so the list is just those answers.

## 7. When NOT to use one
- If it needs more than one `if`, a loop inside a loop, or you can't read it out loud in one breath, **use a normal loop**.
- Don't use a comprehension just to run `print(...)` on each item. A comprehension is for **building** a list.
- Shorter is not always clearer. **Readable first.**

---

## ✍️ Exercises: `day10.py`
Write the loop version **first**, then the one-line version, and check that both print the same.
1. **Squares:** the squares of `1` to `10`.
2. **Evens:** from `[3, 8, 5, 12, 7, 10]`, keep only the even numbers.
3. **Long words:** from `["sun", "moon", "star", "sky", "comet"]`, keep the words longer than 3 letters, in capitals.
4. **Labels:** for `[1, 2, 3, 4, 5]`, make a list of `"even"` / `"odd"`.
5. **Word lengths:** a dictionary from `["red", "green", "blue"]` to each word's length.
6. **Count with a filter:** how many numbers in `[4, 15, 9, 22, 11, 3]` are bigger than 10? (hint: build the filtered list, then `len(...)`)

**Bonus 🧠:** rewrite your LeetCode **1431** answer as a one-line comprehension, or **2161** with three comprehensions.

## 🗣 Explain it back
- Where does the `if` go when you want to **drop** items, and where when you want to **change** items?
- Why is `[n for n in nums if n > 2 else 0]` an error?
- When is a normal loop the better choice?
