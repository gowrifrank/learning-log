# pandas and PyTorch: tables and learning machines
> Two giants that stand on NumPy's shoulders.

::: story The shoebox of paper slips
Uncle Raju writes every sale on a slip: day, drink, how many. At the end of the month there is a shoebox full of slips. "Which drink earned the most? On which day did we sell the least? And what about the slip where I forgot the number?"

Meera could write loops for each question. Or she tips the shoebox into a **table** and asks in one line each.
:::

**pandas** is the library for tables, as in a spreadsheet, but with code. The table is called a **DataFrame**. One column is a **Series**. Under the hood a column is a block of equal values, so NumPy's rule holds here, too: one order for the whole column.

pandas isn't part of Python: `uv add pandas`. The outputs in this chapter's first half come from a real run with pandas 3.1.

## The shoebox becomes a table

```py
import pandas as pd

df = pd.DataFrame({
    "day":   ["Mon", "Mon", "Tue", "Tue", "Wed"],
    "drink": ["chai", "milk", "chai", "soda", "chai"],
    "sold":  [47, 9, 52, 14, None],          # Wednesday: the number is missing
})
print(df)
```
```out
   day drink  sold
0  Mon  chai  47.0
1  Mon  milk   9.0
2  Tue  chai  52.0
3  Tue  soda  14.0
4  Wed  chai   NaN
```

The numbers on the left are the **index**: the names of the rows. And look at Wednesday: `None` became **NaN**, *not a number*, the hole in the table. Because of that hole the whole column turned from `47` to `47.0`: the usual whole-number column has no way to write "missing".

Real life begins like this:

```py
df = pd.read_csv("sales.csv")               # also read_excel, read_json, read_sql, read_parquet
df.head()                                   # the first five rows
df.info()                                   # columns, types, how many are missing
df.describe()                               # mean, smallest, largest, quarters
```

## The seven moves

| I want to … | I write |
|---|---|
| pick a column | `df["sold"]` |
| pick rows by a question | `df[df["sold"] > 10]` |
| two questions | `df[(df["sold"] > 10) & (df["drink"] == "chai")]` |
| rows and columns by name | `df.loc[2, "sold"]`, `df.loc[df["day"] == "Mon", ["drink", "sold"]]` |
| rows and columns by place | `df.iloc[0, 1]` |
| a new column | `df["rupees"] = df["sold"] * 12` |
| sort | `df.sort_values("sold", ascending=False)` |

Now all in one go:

```py
print(df.isna().sum().to_dict())                          # how many holes per column?
df["sold"] = df["sold"].fillna(0).astype(int)             # a decision: missing means 0
df["rupees"] = df["sold"] * df["drink"].map({"chai": 12, "milk": 15, "soda": 20})
print(df[df["rupees"] > 200])
```
```out
{'day': 0, 'drink': 0, 'sold': 1}
   day drink  sold  rupees
0  Mon  chai    47     564
2  Tue  chai    52     624
3  Tue  soda    14     280
```

::: warn Filling a hole is a decision, not a cleaning job
Did Uncle Raju sell *nothing* on Wednesday, or did he forget to write it down? `fillna(0)` claims the first. `dropna()` throws the row away. `fillna(df["sold"].mean())` guesses. All three give a tidy table, and three different answers. Ask the person with the shoebox.
:::

## groupby: the question of questions

"How much did **each** drink earn?" Whenever you hear *each* or *per*, think `groupby`.

```flow
Split | one heap of rows per drink
Apply | add up every heap
Combine | one row per drink
```

```py
print(df.groupby("drink")["rupees"].agg(["sum", "mean", "count"])
        .sort_values("sum", ascending=False))
```
```out
        sum   mean  count
drink                    
chai   1188  396.0      3
soda    280  280.0      1
milk    135  135.0      1
```

::: fun You have done this by hand
`groupby` + `sum` is the counting dictionary of chapter 13: `total[drink] += rupees`. Write it once by yourself, then never again.
:::

A **pivot table** is a groupby with two questions, one down the side and one across the top:

```py
print(df.pivot_table(index="day", columns="drink", values="sold",
                     aggfunc="sum", fill_value=0))
```
```out
drink  chai  milk  soda
day                    
Mon      47     9     0
Tue      52     0    14
Wed       0     0     0
```

## merge: two shoeboxes

The costs are in another table. `merge` puts them together by a shared column, like a `JOIN` in SQL (chapter 30).

```py
costs = pd.DataFrame({"drink": ["chai", "milk"], "cost": [5, 9]})
print(df.merge(costs, on="drink", how="left")[["day", "drink", "cost"]])
```
```out
   day drink  cost
0  Mon  chai   5.0
1  Mon  milk   9.0
2  Tue  chai   5.0
3  Tue  soda   NaN
4  Wed  chai   5.0
```

| `how=` | Keeps |
|---|---|
| `"left"` | every row of the left table; holes where the right one has nothing (soda!) |
| `"inner"` | only rows that exist in both. Soda disappears **without a word** |
| `"outer"` | everything from both |

::: tip Count before and after
Write `len(df)` before and after every merge. If the number grew, a key was there twice in the right table. If it shrank, something found no partner. Half of all wrong reports in the world come from a merge nobody counted.
:::

## Three traps

1. **Loops over rows.** `for i, row in df.iterrows()` builds a new Series for every row. Ask the whole column instead: `df["a"] * df["b"]`, `.map`, `.str.lower()`, `np.where(df["sold"] > 40, "good", "slow")`.
2. **Changing a copy.** `df[df["day"] == "Mon"]["sold"] = 0` changes a temporary table that is thrown away. Since pandas 3 this never changes the original. Say it in one step: `df.loc[df["day"] == "Mon", "sold"] = 0`.
3. **`and` instead of `&`.** `and` wants one yes or no, a column has many. Use `&`, `|`, `~`, with brackets around each question.

## When the table gets big

| Format | What it is |
|---|---|
| CSV | text. Everybody can read it. But it's large, every number has to be parsed again, and the types are forgotten |
| Parquet | columns packed one after the other. Small, keeps the types, and reads only the columns you ask for |

```py
df.to_parquet("sales.parquet")                                  # needs pyarrow
small = pd.read_parquet("sales.parquet", columns=["drink", "sold"])
```

And there are younger relatives. **Polars** looks similar, uses all processor cores, and can plan a chain of steps before it starts (`scan_parquet(...).filter(...).collect()`). **DuckDB** lets you ask SQL questions straight to a file. Learn pandas first: it's what most code, courses and colleagues speak. The ideas (filter, groupby, join) move with you.

## PyTorch: NumPy that can learn

::: story Pixel learns the price
Pixel doesn't know the price rule of a taxi. He sees five rides: how far, how much. He guesses a rule: "*zero* per kilometre, plus *zero*." Terrible. So he looks how wrong he was, turns both knobs a tiny bit in the better direction, and tries again. Two thousand times.

After that he knows the rule. Nobody told him.
:::

A **tensor** is an array like NumPy's, with two extra powers:

| Extra power | What for |
|---|---|
| it can live on a graphics card | thousands of small workers at once |
| it remembers how it was calculated | so PyTorch can tell for each knob: *which direction makes the mistake smaller?* |

The second power is called **autograd**. We can build the whole idea with NumPy only, by working out the direction ourselves:

```python
import numpy as np
km    = np.array([1.0, 2.0, 3.0, 5.0, 8.0])
price = np.array([45.0, 60.0, 75.0, 105.0, 150.0])     # secret rule: 30 + 15 per km
per_km, base = 0.0, 0.0
for step in range(2001):
    wrong = per_km * km + base - price                 # how far off, for every ride
    if step in (0, 10, 100, 500, 2000):
        print(f"{step:5d}  {per_km:6.2f} per km + {base:6.2f}   mistake {np.mean(wrong ** 2):9.4f}")
    per_km -= 0.02 * np.mean(2 * wrong * km)           # turn each knob a little, downhill
    base   -= 0.02 * np.mean(2 * wrong)
```
```out
    0    0.00 per km +   0.00   mistake 8955.0000
   10   19.38 per km +   6.61   mistake  163.6659
  100   16.54 per km +  21.79   mistake   20.1765
  500   15.01 per km +  29.92   mistake    0.0018
 2000   15.00 per km +  30.00   mistake    0.0000
```

That's **training**. Every neural network on Earth is taught by these four lines: guess, measure the mistake, find the downhill direction, take a small step. The only difference is the number of knobs: 2 here, billions there.

In PyTorch the two hand-made lines disappear, because `backward()` finds the directions for any formula:

```py
import torch
km    = torch.tensor([[1.0], [2.0], [3.0], [5.0], [8.0]])
price = torch.tensor([[45.0], [60.0], [75.0], [105.0], [150.0]])

model = torch.nn.Linear(1, 1)                              # two knobs: weight and bias
helper = torch.optim.SGD(model.parameters(), lr=0.02)
for step in range(2001):
    mistake = torch.nn.functional.mse_loss(model(km), price)
    helper.zero_grad()                                     # forget the old directions
    mistake.backward()                                     # which way is downhill, for every knob?
    helper.step()                                          # a small step
```

Swap `Linear(1, 1)` for a big network and the taxi rides for pictures, and the loop stays the same. To use a graphics card, both model and data move there: `model.to("cuda")`, `km.to("cuda")`.

::: warn Three classic PyTorch mistakes
- **`zero_grad()` forgotten:** the directions of all steps pile up, and the model runs off a cliff.
- **Model on the card, data in normal memory:** "Expected all tensors to be on the same device".
- **`print(mistake.item())` in every step on a graphics card:** each `.item()` makes the fast card wait for the slow processor. Print every hundredth step.
:::

## Who is who

| Library | In one line |
|---|---|
| NumPy | arrays, the foundation of all |
| pandas / Polars | tables |
| Matplotlib | charts |
| SciPy | more maths: optimising, statistics, signals |
| scikit-learn | classic machine learning: `model.fit(X, y)`, `model.predict(X)` |
| PyTorch | neural networks, with graphics cards |
| JAX | NumPy with autograd and a compiler |

::: job In the interview
"How do you speed up slow pandas code?" A good answer has an order: first measure; read only the columns you need (Parquet); replace `iterrows` and `apply(axis=1)` with column operations; use the right types (`category` for words that repeat); only then think about Polars, DuckDB or more machines.
:::

::: can I can …
- [ ] load a table, look at it with `head`, `info`, `describe`, and find its holes
- [ ] filter rows, add a column and sort
- [ ] hear "per" or "each" and answer with `groupby`
- [ ] merge two tables and check the number of rows
- [ ] explain training in four steps, with the taxi
:::

::: quiz
Q: Why did `47` become `47.0` in our table?
A: One number was missing. The hole is written as NaN, which is a float, and a column has one type for all its values.
Q: What does `how="inner"` do with soda, which has no entry in the cost table?
A: The row disappears, without an error. That's why you count rows before and after.
Q: Why is `for i, row in df.iterrows()` slow?
A: Python handles every row by itself and builds a new object each time. A column operation gives one order for the whole block.
Q: What does `backward()` do?
A: It works out for every knob of the model in which direction the mistake gets smaller. The step itself is taken by the optimiser.
Q: What does training look like in four words?
A: Guess, measure, direction, step.
:::
