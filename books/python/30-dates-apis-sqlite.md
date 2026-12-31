# Dates, web APIs and databases
> The three things that nearly every real program touches.

::: story The night train
The night train leaves on Monday at 23:50 and arrives at 00:40. "It needs minus twenty-three hours!" calls Bittu, who has only subtracted the clock.

"And in the country where it is going, it is already an hour later," says Uncle Raju. "And in summer they turn the clock."

Meera closes the exercise book. "Time," she says, "is not a number."
:::

## Dates and times

```python
from datetime import datetime, date, timedelta, timezone
from zoneinfo import ZoneInfo

leave = datetime(2028, 1, 31, 23, 50)
arrive = datetime(2028, 2, 1, 0, 40)
print(arrive - leave, (arrive - leave).total_seconds() / 60)
print(date(2028, 2, 28) + timedelta(days=2), date(2028, 2, 29).strftime("%A, %d %B"))
print(datetime.strptime("07.03.2028 06:15", "%d.%m.%Y %H:%M").isoformat())
print(date.fromisoformat("2028-01-31").isocalendar().week)
```
```out
0:50:00 50.0
2028-03-01 Tuesday, 29 February
2028-03-07T06:15:00
5
```

`strftime` = time → text (**f**ormat). `strptime` = text → time (**p**arse).

With time zones:

```python
india = datetime(2028, 7, 1, 9, 0, tzinfo=ZoneInfo("Asia/Kolkata"))
print(india.astimezone(ZoneInfo("Europe/Berlin")).strftime("%H:%M"),
      india.astimezone(timezone.utc).strftime("%H:%M"))
```
```out
05:30 03:30
```

::: key Three rules for time
1. **Store in UTC** (world time) and in ISO form: `2028-07-01T03:30:00+00:00`.
2. Turn it into local time only at the last moment, for showing.
3. For measuring durations take `time.perf_counter()`, never the wall clock. The wall clock may jump.
:::

## Talking to a web API

An **API** is a counter for programs: you ask in a fixed form, you get JSON back.

| Verb | Means | Answer code | Means |
|---|---|---|---|
| GET | give me | 200, 201 | fine, created |
| POST | here is something new | 400 | your question is wrong |
| PUT, PATCH | replace, change | 401, 403 | who are you? you may not |
| DELETE | remove | 404 | does not exist |
| | | 429 | too many questions, slow down |
| | | 500 and up | the server is ill |

```py
import httpx                                          # uv add httpx

def train_status(number: int) -> dict:
    r = httpx.get(f"https://api.example.com/trains/{number}",
                  params={"lang": "en"},
                  headers={"Authorization": f"Bearer {KEY}"},
                  timeout=10)                         # never without a timeout
    r.raise_for_status()                              # turn 4xx and 5xx into an error
    return r.json()
```

A good guest: always sets a **timeout**, waits longer after each failure (1 s, 2 s, 4 s: *exponential backoff*), respects the limits and keeps answers instead of asking for the same thing a hundred times.

And the other side, your own counter, in ten lines:

```py
from fastapi import FastAPI                           # uv add "fastapi[standard]"
app = FastAPI()
MENU = {"chai": 12, "milk": 15}

@app.get("/price/{drink}")
def price(drink: str, glasses: int = 1) -> dict:      # the type hints are really checked here
    return {"drink": drink, "total": MENU[drink] * glasses}
```

`uv run fastapi dev main.py`, open `http://127.0.0.1:8000/docs`, and you have a page to try it out.

## SQLite: a real database in one file

JSON must be read and written as a whole. A database finds one row among millions, and nothing is lost when the light goes out. SQLite is in every phone, and in Python it is built in.

```python
import sqlite3
db = sqlite3.connect(":memory:")                      # or "stall.db"
db.execute("CREATE TABLE sale (id INTEGER PRIMARY KEY, name TEXT, drink TEXT, rupees INTEGER)")
rows = [("Asha", "chai", 12), ("Chen", "milk", 15), ("Asha", "milk", 15), ("Devi", "chai", 24)]
with db:                                              # all or nothing
    db.executemany("INSERT INTO sale (name, drink, rupees) VALUES (?, ?, ?)", rows)

for row in db.execute("SELECT name, SUM(rupees) AS s FROM sale GROUP BY name ORDER BY s DESC"):
    print(row)
wanted = "chai"
print(db.execute("SELECT COUNT(*), AVG(rupees) FROM sale WHERE drink = ?", (wanted,)).fetchone())
```
```out
('Asha', 27)
('Devi', 24)
('Chen', 15)
(2, 18.0)
```

SQL in one breath:

| Word | Does |
|---|---|
| `SELECT … FROM …` | which columns, from which table |
| `WHERE` | which rows |
| `GROUP BY` | make piles, with `SUM`, `COUNT`, `AVG` for each |
| `HAVING` | which piles |
| `ORDER BY … LIMIT 10` | sort, only the first ten |
| `JOIN … ON` | lay two tables side by side by a common key |

```python
db.execute("CREATE TABLE customer (name TEXT PRIMARY KEY, train INTEGER)")
db.executemany("INSERT INTO customer VALUES (?, ?)", [("Asha", 12633), ("Devi", 16102)])
q = """SELECT c.train, SUM(s.rupees) FROM sale s
       JOIN customer c ON c.name = s.name GROUP BY c.train ORDER BY c.train"""
print(db.execute(q).fetchall())
db.execute("CREATE INDEX by_name ON sale(name)")      # a register: finding instead of searching
```
```out
[(12633, 27), (16102, 24)]
```

::: warn Never glue SQL together from text
```python
evil = "x' OR '1'='1"
print(len(db.execute(f"SELECT * FROM sale WHERE name = '{evil}'").fetchall()), "rows stolen")
print(len(db.execute("SELECT * FROM sale WHERE name = ?", (evil,)).fetchall()), "rows, safe")
```
```out
4 rows stolen
0 rows, safe
```
With an f-string, a clever "name" becomes part of the command. That is called **SQL injection**, and it is one of the oldest and most expensive holes in the world. Always use the question marks.
:::

::: job In the interview
**"What is an index?"** An extra sorted structure (usually a B-tree) that finds rows in log n steps instead of reading all. It costs space and makes writing a little slower. **"What is a transaction?"** Several changes as one: all of them or none.
:::

::: can I can…
- subtract two times across midnight
- say what the codes 200, 404 and 429 mean
- write SELECT with WHERE and GROUP BY
- explain why the question mark in SQL matters
:::

::: quiz
Q: In which time zone do you store times?
A: In UTC. Local time only for showing.
Q: Why always a timeout?
A: Without it your program may wait for ever for a dead server.
Q: What does GROUP BY name do together with SUM(rupees)?
A: One pile per name, and for each pile the sum.
Q: How do you protect yourself from SQL injection?
A: With placeholders (?) and a tuple of values, never with text glued together.
:::
