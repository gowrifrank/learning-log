# Regular expressions: search with a stencil
> A tiny language for patterns in text. Ugly at first sight, a superpower at second.

::: story The stencil
A telegram clerk has a cardboard stencil with holes. He lays it on the page and slides it along. Wherever *two digits, a colon, two digits* show through the holes, it is a time.

He does not read the page. He does not know the language. And he finds every train on it in ten seconds.
:::

## The first stencil

```python
import re
page = "The 07:15 is late, the 12:05 is on time. Ask for Asha, phone 555-0142."
print(re.findall(r"\d\d:\d\d", page))
m = re.search(r"(\d+)-(\d+)", page)
print(m.group(), m.group(1), m.span())
```
```out
['07:15', '12:05']
555-0142 555 (61, 69)
```

`\d` = one digit. Always write the pattern as a raw text `r"…"`, so that Python leaves the backslashes alone.

## The alphabet of stencils

| Piece | Fits | | How often | Means |
|---|---|---|---|---|
| `.` | any one character | | `*` | 0 or more |
| `\d` `\w` `\s` | digit; letter, digit or `_`; space | | `+` | 1 or more |
| `\D` `\W` `\S` | the opposite | | `?` | 0 or 1 |
| `[aeiou]` | one of these | | `{3}` | exactly 3 |
| `[^aeiou]` | none of these | | `{2,4}` | 2 to 4 |
| `[a-z0-9]` | from … to | | `a\|b` | a or b |
| `^` `$` | beginning, end | | `( )` | group: remember this part |
| `\b` | edge of a word | | `(?: )` | group without remembering |

```python
tests = {
    r"^\d{4}-\d{2}-\d{2}$": ["2026-10-09", "26-10-9"],
    r"\bchai\b":            ["one chai please", "chairman"],
    r"^[\w.]+@[\w.]+\.\w+$": ["asha@example.com", "asha@home"],
    r"colou?r":             ["color", "colour"],
}
for pattern, words in tests.items():
    print(f"{pattern:<24}", [bool(re.search(pattern, w)) for w in words])
```
```out
^\d{4}-\d{2}-\d{2}$      [True, False]
\bchai\b                 [True, False]
^[\w.]+@[\w.]+\.\w+$     [True, False]
colou?r                  [True, True]
```

## Greedy and modest

```python
html = "<b>chai</b> and <b>milk</b>"
print(re.findall(r"<b>(.*)</b>", html))        # greedy: as much as possible
print(re.findall(r"<b>(.*?)</b>", html))       # modest: as little as possible
```
```out
['chai</b> and <b>milk']
['chai', 'milk']
```

One question mark. It is the most frequent regex mistake in the world.

## Names, replacing, cutting

```python
line = "10:05 SALE chai x3 (Asha)"
p = re.compile(r"(?P<time>\d+:\d+) SALE (?P<drink>\w+) x(?P<n>\d+)")
print(p.search(line).groupdict())
print(re.sub(r"\d", "#", "Card 1234, code 99"))
print(re.sub(r"(\w+), (\w+)", r"\2 \1", "Lovelace, Ada"))      # \1, \2: the groups
print(re.split(r"[,;\s]+", "chai, milk;  soda water"))
```
```out
{'time': '10:05', 'drink': 'chai', 'n': '3'}
Card ####, code ##
Ada Lovelace
['chai', 'milk', 'soda', 'water']
```

`re.compile` makes sense when you use the same pattern in a loop. `re.fullmatch` wants the *whole* text to fit, best for checking inputs.

## When not to use it

::: warn The famous joke
*"Some people, when confronted with a problem, think: I know, I'll use regular expressions. Now they have two problems."*

| Task | Better |
|---|---|
| does it start with …? is … in it? | `startswith`, `in` |
| cut at a comma | `split`, `csv` |
| read HTML | BeautifulSoup |
| read JSON | `json` |
| nested brackets | a stack (chapter 46): regex cannot count levels |

And some patterns such as `(a+)+$` can take *years* on a nasty input. Never build a pattern from the text of strangers without `re.escape`.
:::

## Text in many languages

```python
import unicodedata
for word in ["chai", "चाय", "தேநீர்", "☕"]:
    print(word, len(word), len(word.encode("utf-8")), "bytes")
a, b = "é", "e\u0301"                            # one sign, or e plus accent
print(a == b, unicodedata.normalize("NFC", b) == a)
print("STRASSE".casefold() == "straße".casefold())
```
```out
chai 4 4 bytes
चाय 3 9 bytes
தேநீர் 6 18 bytes
☕ 1 3 bytes
False True
True
```

Three things to take home:

1. A **character** is a number in the big Unicode table. **UTF-8** turns it into 1 to 4 bytes.
2. What you *see* as one sign can be several characters. That is why the Tamil word counts more than its visible signs.
3. Texts from different sources: `normalize` before you compare.

`str` = characters, for people. `bytes` = numbers 0 to 255, for files and cables. `encode` goes there, `decode` comes back.

::: tip Practise with a picture
On [regex101.com](https://regex101.com) you see at once what each part of your pattern catches, with an explanation. Choose "Python" on the left.
:::

::: job In the interview
Regex is rarely asked in coding rounds, but often needed at work: log files, cleaning up data. If a text problem can be solved with `split` and a loop, do it that way. Everybody can follow that.
:::

::: can I can…
- find all times in a text
- explain greedy and modest
- take parts out with groups
- say when regex is the wrong tool
:::

::: quiz
Q: What does \b mean?
A: The edge of a word. \bchai\b does not find "chairman".
Q: Difference between .* and .*? ?
A: Greedy (as much as possible) and modest (as little as possible).
Q: Which function checks that the whole text fits the pattern?
A: re.fullmatch
Q: Why can regex not check nested brackets?
A: It cannot count how deep it is. You need a stack.
Q: What is the difference between str and bytes?
A: str holds characters, bytes holds raw numbers from 0 to 255. encode and decode translate.
:::
