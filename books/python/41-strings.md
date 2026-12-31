# Strings: beads on a thread
> A text is a row of characters that nobody may change. Both halves of this sentence matter.

::: story The bead chain
Devi threads letters onto a string: C-H-A-I. She wants to swap the H. That doesn't work without cutting the chain, so she threads a **new** one. With four beads no problem. With a chain of a million beads, and a swap for every single bead, she'd still be sitting there next Diwali.
:::

A string is an array of characters, and it's **immutable**. Everything you know about arrays holds (`s[i]` is O(1)), but every "change" builds a new string.

## Building: collect, then join

```python
import time
def slow(n):
    parts = ""
    for _ in range(n): parts = "x" + parts       # new chain every time
    return parts
def fast(n):
    parts = []
    for _ in range(n): parts.append("x")
    return "".join(parts)                        # threaded once

for n in (50_000, 200_000):
    t = time.perf_counter(); slow(n); a = time.perf_counter() - t
    t = time.perf_counter(); fast(n); b = time.perf_counter() - t
    print(n, "slow is clearly slower:", a > 3 * b)
```
```out
50000 slow is clearly slower: True
200000 slow is clearly slower: True
```

The slow one is O(n²): 1 + 2 + 3 + … beads. In interviews always collect in a list and `"".join(...)` at the end.

## Characters are numbers

```python
print(ord("a"), ord("z"), ord("A"), ord("0"), chr(100))

def shift(text, k):
    """Caesar's secret writing: every letter k places further on."""
    out = []
    for c in text:
        if c.islower(): out.append(chr((ord(c) - ord("a") + k) % 26 + ord("a")))
        else: out.append(c)
    return "".join(out)

print(shift("chai at five", 3), "|", shift(shift("chai at five", 3), -3))
```
```out
97 122 65 48 d
fkdl dw ilyh | chai at five
```

`ord(c) - ord("a")` turns a letter into its number from 0 to 25. With it, a list with 26 boxes can replace a dict:

```python
def fingerprint(word):
    boxes = [0] * 26
    for c in word: boxes[ord(c) - ord("a")] += 1
    return tuple(boxes)                          # a tuple may be a key in a dict

print(fingerprint("listen") == fingerprint("silent"), fingerprint("abca")[:4])
```
```out
True (2, 1, 1, 0)
```

Two words are **anagrams** if their fingerprints are the same.

## Palindromes: from outside or from inside?

A palindrome reads the same from both ends: *madam*, *level*. Checking: two fingers from outside to inside.

```python
def is_palindrome(s):
    s = [c.lower() for c in s if c.isalnum()]
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]: return False
        i += 1; j -= 1
    return True

print(is_palindrome("A man, a plan, a canal: Panama"), is_palindrome("chai"))
```
```out
True False
```

**Finding** the longest one inside a text goes the other way round: from every middle to the outside. There are 2n − 1 middles: on a letter (*le**v**el*) and between two (*no**|**on*).

```python
def longest_palindrome(s):
    def grow(i, j):
        while i >= 0 and j < len(s) and s[i] == s[j]:
            i -= 1; j += 1
        return s[i + 1:j]
    best = ""
    for m in range(len(s)):
        best = max(best, grow(m, m), grow(m, m + 1), key=len)
    return best

print(longest_palindrome("babad"), longest_palindrome("xxnoonyz"))
```
```out
bab noon
```

```array
x x n o o n y z | 3,4 | middle
x x n o o n y z | 2,3,4,5 | grown
```

Time O(n²), space O(1). (A trick called Manacher does it in O(n). Hardly anyone asks for it, chapter 69 mentions it.)

## Searching a text in a text

`"needle" in haystack` and `haystack.find("needle")` are fast C code. The simple idea behind it: try at every place.

```python
def find(text, word):
    for i in range(len(text) - len(word) + 1):
        if text[i:i + len(word)] == word: return i
    return -1

print(find("the chai is hot", "chai"), find("the chai", "tea"))
```
```out
4 -1
```

O(n · m) in the worst case. How to do it in O(n + m) is shown by KMP in chapter 69.

## Taking text apart: the little parser

Many interview problems are "read this text correctly": `"3[a2[c]]"`, `"12+3*4"`, `"  -42abc"`. The basic form is always a finger that walks and collects digits:

```python
def numbers(s):
    out, i = [], 0
    while i < len(s):
        if s[i].isdigit():
            n = 0
            while i < len(s) and s[i].isdigit():
                n = n * 10 + int(s[i]); i += 1       # 4, then 42, then 427
            out.append(n)
        else:
            i += 1
    return out

print(numbers("train 12627 leaves at 5:20 from platform 1"))
```
```out
[12627, 5, 20, 1]
```

`n = n * 10 + digit` is worth remembering: this is how you build a number from left to right.

## Squeezing

```python
from itertools import groupby

def squeeze(s): return "".join(c + str(len(list(g))) for c, g in groupby(s))
print(squeeze("aaabccdddd"))
```
```out
a3b1c2d4
```

You should also be able to do this **without** `groupby`: remember the current character and a counter. When the character changes, write both down. **And don't forget the last group after the loop.** That's the classic mistake here.

::: warn Text from all over the world
`len("é")` can be 1 or 2, depending on how it was typed: as one character, or as e plus an accent. An emoji with a skin colour consists of several characters. `unicodedata.normalize("NFC", s)` makes them comparable. In interviews ask: *"Only small letters a to z?"* This is a good question, not a silly one.
:::

::: job Problems for practice
| Problem | Idea |
|---|---|
| 242 Valid Anagram, 49 Group Anagrams | fingerprint |
| 125 Valid Palindrome, 680 Valid Palindrome II | two fingers |
| 5 Longest Palindromic Substring, 647 Palindromic Substrings | grow from the middle |
| 8 String to Integer | careful walking, every special case |
| 14 Longest Common Prefix | compare column by column with `zip` |
| 271 Encode and Decode Strings | write the length in front: `4#chai` |
| 6 Zigzag Conversion | one list per row |
:::

::: can I can …
- [ ] explain why building in a loop with `+` can be slow
- [ ] turn a letter into 0 to 25 and back
- [ ] check palindromes from outside and find them from inside
- [ ] read a number with several digits by hand
- [ ] ask the right questions about the characters
:::

::: quiz
Q: What is `chr(ord("a") + 2)`?
A: "c".
Q: Why does `fingerprint` return a tuple and not a list?
A: So that it can be a key in a dict. Lists can be changed and therefore aren't allowed as keys.
Q: Why are there 2n − 1 middles?
A: n on the letters (odd length) and n − 1 between them (even length).
Q: What's most often forgotten when squeezing "aaab"?
A: The last group: after the loop, it still has to be written down.
Q: How do you pack several strings into one so that they can be separated again, whatever they contain?
A: Write the length and a separator in front of each, e.g. `4#chai3#tea`. A comma alone is not enough, because it may occur in the text.
:::
