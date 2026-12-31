# Files, CSV and JSON: memory that survives
> Everything in a variable is gone when the light goes out. Files stay.

::: story The power cut
Five minutes past seven, the light goes out. When it comes back, Meera's program has forgotten everything: 212 glasses, all the credit pages, the whole day.

"My memory is like your blackboard," writes Pixel. "Power off, wiped clean. If you want to keep something, write it into a *book*."

"Which book?"

"A file."
:::

## Writing and reading

```python
with open("sales.txt", "w", encoding="utf-8") as f:       # w = write a new one
    f.write("chai 47\n")                                   # \n: you must end the line yourself
    f.write("coffee 9\n")

with open("sales.txt", "a", encoding="utf-8") as f:       # a = add at the end
    f.write("milk 15\n")

with open("sales.txt", encoding="utf-8") as f:            # no letter: read
    for line in f:                                         # line by line, also with huge files
        name, amount = line.split()
        print(f"{name:<7}{int(amount) * 2}")
```
```out
chai   94
coffee 18
milk   30
```

| Letter | Means | Careful |
|---|---|---|
| `"r"` | read (the default) | the file must exist |
| `"w"` | write | **wipes an existing file at once** |
| `"a"` | add at the end | |
| `"x"` | write, but only if it does not exist yet | safe |
| `"rb"` `"wb"` | bytes, for pictures and the like | no text |

`with` closes the file for you, even when an error happens in between. Always use it.

::: warn encoding="utf-8"
Text is stored as numbers, and there are several tables for it. On Windows, older Python versions used an old table, and `नमस्ते` or `₹` became rubbish. Always write `encoding="utf-8"`. (Since Python 3.15 it is the standard everywhere.)
:::

## Paths, the modern way

```python
from pathlib import Path

folder = Path("data") / "december"            # the / joins paths on every system
folder.mkdir(parents=True, exist_ok=True)
file = folder / "note.txt"
file.write_text("Tea is almost gone.", encoding="utf-8")      # a whole file in one go
print(file.read_text(encoding="utf-8"))
print(file.name, file.stem, file.suffix, file.exists())
print([p.name for p in Path(".").glob("*.txt")])              # all text files here
```
```out
Tea is almost gone.
note.txt note .txt True
['sales.txt']
```

"File not found" nearly always means: the program is running in another folder than you think. `print(Path.cwd())` shows where you are. `Path(__file__).parent` is the folder of the program itself.

## CSV: tables as text

CSV is the language that every spreadsheet speaks. One line per row, commas between.

```python
import csv
rows = [["item", "price", "note"], ["chai", 12, "with ginger, hot"], ["milk", 15, ""]]
with open("menu.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

with open("menu.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):                     # each row as a dictionary
        print(row["item"], int(row["price"]) + 1, repr(row["note"]))
print(Path("menu.csv").read_text().splitlines()[1])
```
```out
chai 13 'with ginger, hot'
milk 16 ''
chai,12,"with ginger, hot"
```

Do not cut CSV lines yourself with `split(",")`. The note *"with ginger, hot"* contains a comma, and the module knows how to handle it (look at the quotes in the last line). And: everything that comes out of a CSV is **text**. `int()` is your job.

## JSON: dictionaries that travel

JSON is how programs talk to each other on the internet. It looks almost like Python:

```python
import json
stall = {"name": "Raju Chai", "open": True, "owner": None, "prices": {"chai": 12}, "days": [1, 2, 3]}
text = json.dumps(stall)                      # dumps = dump to a String
print(text)
back = json.loads(text)                       # loads = load from a String
print(back["prices"]["chai"] + 1, back == stall)

with open("stall.json", "w", encoding="utf-8") as f:
    json.dump(stall, f, indent=2, ensure_ascii=False)      # without s: directly into a file
with open("stall.json", encoding="utf-8") as f:
    print(json.load(f)["days"])
```
```out
{"name": "Raju Chai", "open": true, "owner": null, "prices": {"chai": 12}, "days": [1, 2, 3]}
13 True
[1, 2, 3]
```

| | text (string) | file |
|---|---|---|
| Python → JSON | `json.dumps(x)` | `json.dump(x, f)` |
| JSON → Python | `json.loads(s)` | `json.load(f)` |

Small print: `True` becomes `true`, `None` becomes `null`, tuples come back as lists, and **all keys come back as text** (`{1: "a"}` becomes `{"1": "a"}`).

## Which format when?

| You have | Take |
|---|---|
| a table | CSV; for large data Parquet (chapter 35) |
| nested things, settings, messages | JSON |
| settings that people edit by hand | TOML (`tomllib`) or YAML |
| many records, searching, several programs | a database: SQLite (chapter 30) |
| Python objects only for yourself | `pickle`, but **never** open a pickle from strangers: it can run any code |

## Saving without losing

What if the light goes out *while* you write? Half a file. The professional's way: write a second file, then swap the names. The swap is one single step.

```python
import os
def save_safely(path, data):
    helper = Path(str(path) + ".tmp")
    helper.write_text(json.dumps(data), encoding="utf-8")
    os.replace(helper, path)                 # old or new, never half

save_safely("stall.json", {"sold": 212})
print(json.loads(Path("stall.json").read_text()))
```
```out
{'sold': 212}
```

::: try The credit book, for real
Write a program with three commands: `add Asha 12`, `pay Asha`, `show`. It keeps the amounts in `book.json` and still knows them tomorrow. You now have everything you need for it.
:::

::: can I can…
- write, extend and read a text file with `with`
- say what `"w"` does to an existing file
- read a CSV into dictionaries and turn prices into numbers
- save a dictionary as JSON and load it again
:::

::: quiz
Q: What is the difference between json.dump and json.dumps?
A: dump writes into a file, dumps gives back a string.
Q: You open an old file with "w" and write nothing. What is in it?
A: Nothing. "w" empties it at once.
Q: Why not cut CSV lines with split(",")?
A: A field may contain a comma itself. The csv module knows the quoting rules.
Q: You save {1: "a"} as JSON and load it. Is d[1] still there?
A: No. The key is now the text "1".
Q: Why use `with` to open a file?
A: The file is closed in any case, even when an error happens.
:::
