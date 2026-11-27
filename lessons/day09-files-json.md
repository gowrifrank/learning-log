# 📘 Day 09: Files & JSON 📂
Until now, everything your program knew **vanished when it stopped**. Today you learn to **save** data to a file and **load** it back, so it survives.

- **Part A:** plain text files (read, write, append)
- **Part B:** JSON, which saves lists and dictionaries as they are

> ⚠️ Only use **made-up data** in exercises (this repo is public).

---

# Part A: Text files

## 1. Writing a file
```python
with open("notes.txt", "w") as f:
    f.write("first line\n")
    f.write("second line\n")
```
- `open(name, mode)` opens the file. `f` is just a name for it, like a loop variable.
- `"w"` = **write**. It creates the file, or **wipes** it if it already exists. ⚠️
- `\n` = "new line". `write` does **not** add one for you (unlike `print`).
- `with ... :` closes the file automatically when the indented block ends. Always use it.

## 2. Reading a file
```python
with open("notes.txt", "r") as f:
    text = f.read()          # the WHOLE file as one string
print(text)
```
Reading **line by line** (most common):
```python
with open("notes.txt") as f:          # "r" is the default
    for line in f:
        print(line.strip())           # strip() removes the \n at the end
```
- No file with that name → `FileNotFoundError`. Check the spelling and the folder you ran the program from.

## 3. Appending (adding to the end)
```python
with open("notes.txt", "a") as f:
    f.write("third line\n")
```

| Mode | Meaning | File missing? | File exists? |
|---|---|---|---|
| `"r"` | read | ❌ error | reads it |
| `"w"` | write | creates it | **wipes it** ⚠️ |
| `"a"` | append | creates it | adds to the end |

## 4. Files only hold TEXT
```python
with open("score.txt", "w") as f:
    f.write(42)            # ❌ TypeError: write() argument must be str, not int
    f.write(str(42))       # ✅
```
And reading gives text back: `"42"`, not `42`. Use `int(...)` to turn it back (like `input()`!).

---

# Part B: JSON

Saving a dictionary as text by hand is painful. **JSON** is a text format that looks almost exactly like Python lists and dicts. The `json` module converts for you.

## 5. Save (dump) and load
```python
import json

player = {"name": "Asha", "level": 3, "items": ["key", "map"]}

with open("player.json", "w") as f:
    json.dump(player, f)              # dict → file

with open("player.json") as f:
    loaded = json.load(f)             # file → dict
print(loaded["items"])                # ['key', 'map']
```
- `dump` = **save** to a file. `load` = **read** from a file.
- Numbers stay numbers and lists stay lists. No `int()` needed.
- `json.dump(player, f, indent=2)` makes the file easy to read.

## 6. Strings instead of files: `dumps` / `loads`
The extra **s** means **string**:
```python
text = json.dumps({"a": 1})      # '{"a": 1}'  (a str)
back = json.loads(text)          # {'a': 1}    (a dict)
```

## 7. JSON differences to know
| Python | JSON |
|---|---|
| `True` / `False` | `true` / `false` |
| `None` | `null` |
| `'single'` or `"double"` quotes | `"double"` only |
| tuple `(1, 2)` | becomes a list `[1, 2]` |
| set | ❌ can't be saved: convert with `list(...)` first |
| dict keys can be numbers | keys always become **strings**: `{1: "a"}` → `{"1": "a"}` |

---

# 🧪 Exercises (write them in `day09.py`)
1. **Write + read:** write 3 made-up names to `names.txt`, one per line. Read them back and print each one **without** the blank line between them.
2. **Count lines:** count how many lines `names.txt` has (no `len(f.read())`!).
3. **Append:** add a 4th name with `"a"`, then read the file again to check.
4. **Score keeper:** save a number to `score.txt`, read it back, add 10, save it again. (Watch out for text vs number.)
5. **JSON round trip:** save a dict of 3 made-up fruits → prices to `prices.json`, load it, and print the most expensive fruit.
6. **Word counter → JSON:** take a sentence, count each word with the **dictionary counting** pattern (Captain's Room!), save the counts to `counts.json`, then load and print them.

**Bonus:** what happens if you `json.dump` a set? Read the error, then fix it.

# 🗣 Explain it back
- What's the difference between `"w"` and `"a"`?
- Why does reading `"42"` from a file need `int()`, but JSON doesn't?
- What does the `with` block do for you?
