# Finding words in words: KMP, rolling numbers, Z and Manacher
> How do you find a needle in a haystack without ever going back?

::: story The announcement
From the loudspeaker comes an endless row of letters. Meera listens for "ababc". So far she's heard "abab", and now comes an "a". Wrong! Start all over again?

"No," says Raju. "Look: the **end** of what you heard, *ab*, is also the **beginning** of your word. So you already have two letters. Add the new *a*: that makes three. You never have to listen again."
:::

In daily life: `"needle" in text` and `text.find("needle")`. Python's search is written in C and very clever. This chapter is about the **ideas** behind it. They come up again and again.

## The simple way and its weak spot

Put the word at every place and compare: O(n · m). Usually fine. But with "aaaaaaaaab" in "aaaaaa…a" it compares almost all the letters at every place.

## KMP: the word knows itself

Knuth, Morris and Pratt (1977). Before searching, look only at the **pattern**. For each place: how long is the longest *beginning* that's at the same time the *end*?

```python
def borders(p):
    b, k = [0] * len(p), 0
    for i in range(1, len(p)):
        while k and p[i] != p[k]: k = b[k - 1]                 # doesn't fit: the next shorter beginning
        k += p[i] == p[k]
        b[i] = k
    return b

print(borders("ababc"), borders("aabaaab"), borders("chai"))
```
```out
[0, 0, 1, 2, 0] [0, 1, 0, 1, 2, 2, 3] [0, 0, 0, 0]
```

| Pattern | a | b | a | b | c |
|---|---|---|---|---|---|
| border | 0 | 0 | 1 | 2 | 0 |

"abab" has border 2: *ab*ab and ab*ab*.

Now search. `k` = how many letters of the pattern fit right now. If the next one doesn't fit, `k` jumps back to the border. The text runs **only forwards**:

```python
def find_all(text, p):
    b, k, out = borders(p), 0, []
    for i, c in enumerate(text):
        while k and (k == len(p) or c != p[k]): k = b[k - 1]
        k += c == p[k]
        if k == len(p): out.append(i - k + 1)
    return out

print(find_all("abababcababc", "ababc"), find_all("aaaa", "aa"))
```
```out
[2, 7] [0, 1, 2]
```

O(n + m), guaranteed. Why, although there's a `while` in it? `k` grows by at most 1 per letter. So altogether it can't shrink more often than it has grown.

::: tip What else the borders can do
- **Does a word consist of a repeated piece?** (459) Length n, last border b: if `b > 0` and `n % (n − b) == 0`, then yes; the piece has length `n − b`.
- **How many letters must be put in front so that it becomes a palindrome?** (214) Borders of `s + "#" + s[::-1]`.
:::

```python
def piece(s):
    n = len(s) - borders(s)[-1]
    return s[:n] if n < len(s) and len(s) % n == 0 else None

print(piece("abcabcabc"), piece("aaaa"), piece("abcab"))
```
```out
abc a None
```

## Rabin-Karp: turn words into numbers

Read a word as a number: "chai" = c · B³ + h · B² + a · B + i. If the window moves by one letter: take the front one away, times B, add the new one. **O(1)** instead of m comparisons. So that the numbers don't get gigantic, calculate with a remainder (mod).

```python
def same_windows(text, m, B=257, M=(1 << 61) - 1):             # all pieces of length m that occur more than once
    top, h, seen, out = pow(B, m - 1, M), 0, {}, set()
    for i, c in enumerate(text):
        if i >= m: h = (h - ord(text[i - m]) * top) % M
        h = (h * B + ord(c)) % M
        if i >= m - 1:
            w = text[i - m + 1:i + 1]
            if h in seen and text[seen[h]:seen[h] + m] == w: out.add(w)      # check it: two words can have the same number
            seen.setdefault(h, i - m + 1)
    return out

print(same_windows("chaiandchaiandtea", 7))
```
```out
{'chaiand'}
```

::: warn The same number doesn't mean the same word
Different words can by chance get the same number (a **collision**). With a remainder of about 2⁶¹ it's extremely rare, with a small one like 1,000,007 it really happens. So compare afterwards, or calculate with two different remainders.
:::

Where you need it: a virus scanner searches for thousands of patterns at once, `rsync` finds moved blocks, plagiarism checkers compare essays. And together with **binary search over the answer** (chapter 43): *the longest piece that occurs twice* (1044).

## Z: how much looks like the beginning?

`z[i]` = how many letters from place i on are the same as at the beginning. Also O(n), because you use what you already know about the rightmost match found.

```python
def z(s):
    out, l, r = [len(s)] + [0] * (len(s) - 1), 0, 0
    for i in range(1, len(s)):
        k = min(r - i, out[i - l]) if i < r else 0
        while i + k < len(s) and s[k] == s[i + k]: k += 1
        out[i] = k
        if i + k > r: l, r = i, i + k
    return out

print(z("aabxaab"))
p = "ab"; print([i - len(p) - 1 for i, v in enumerate(z(p + "|" + "xabyab")) if v == len(p) and i])
```
```out
[7, 1, 0, 0, 3, 1, 0]
[1, 4]
```

`pattern + "|" + text`: wherever z has the full length of the pattern, there it stands. Many find that easier to understand than KMP.

## Palindromes: from the middle outwards

*The longest piece that reads the same forwards and backwards?* Simple and mostly enough, O(n²): every place is once a middle. And don't forget the gaps between two letters (*abba*).

```python
def longest(s):
    best = ""
    for i in range(len(s)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]: l -= 1; r += 1
            if r - l - 1 > len(best): best = s[l + 1:r]
    return best

print(longest("mymalayalambook"), longest("xabbay"))
```
```out
malayalam abba
```

**Manacher's algorithm** does it in O(n). The idea is like Z: inside a large palindrome everything is mirrored. What you found on the left also counts on the right. So you only have to compare where you haven't looked yet. The separators `#` turn even into odd.

```python
def manacher(s):
    t = "#" + "#".join(s) + "#"; p, mid, right = [0] * len(t), 0, 0
    for i in range(len(t)):
        if i < right: p[i] = min(right - i, p[2 * mid - i])    # the mirror image on the left
        while i - p[i] > 0 and i + p[i] + 1 < len(t) and t[i - p[i] - 1] == t[i + p[i] + 1]: p[i] += 1
        if i + p[i] > right: mid, right = i, i + p[i]
    k = max(range(len(t)), key=p.__getitem__)
    return s[(k - p[k]) // 2:(k + p[k]) // 2], sum((x + 1) // 2 for x in p)

print(manacher("mymalayalambook"), manacher("aaa"))
```
```out
('malayalam', 23) ('aaa', 6)
```

The second number: how many palindromes there are altogether ("aaa": 3 × a, 2 × aa, 1 × aaa = 6).

## An overview

| Question | Tool | Cost |
|---|---|---|
| is the word in there? | `in`, `find` | fast |
| one pattern, guaranteed linear | KMP or Z | n + m |
| many patterns at once | trie with borders (Aho-Corasick) | n + all patterns |
| pieces of equal length | Rabin-Karp | n |
| many questions about beginnings | trie (chapter 55) | word length |
| longest palindrome | from the middle / Manacher | n² / n |
| *any* question about all pieces | suffix array | n log n |

A **suffix array** is the list of all ends of a word, sorted. A tiny version, for looking things up with binary search:

```python
from bisect import bisect_left, bisect_right

s = "banana"; ends = sorted(range(len(s)), key=lambda i: s[i:])
print([s[i:] for i in ends])
key = lambda i: s[i:i + 2]
print("'an' occurs", bisect_right(ends, "an", key=key) - bisect_left(ends, "an", key=key), "times")
```
```out
['a', 'ana', 'anana', 'banana', 'na', 'nana']
'an' occurs 2 times
```

::: job In the interview
KMP by heart is rarely expected. Explain the **idea** ("the pattern knows its own borders") and offer Rabin-Karp or Z.

| Problem | Idea |
|---|---|
| 28 Find the Index of the First Occurrence | KMP |
| 459 Repeated Substring Pattern | borders, or `s in (s + s)[1:-1]` |
| 214 Shortest Palindrome | borders with a mirror image |
| 1392 Longest Happy Prefix | last border |
| 187 Repeated DNA Sequences | windows of 10 |
| 1044 Longest Duplicate Substring | binary search + Rabin-Karp |
| 5 Longest Palindromic Substring | from the middle |
| 647 Palindromic Substrings | from the middle, count |
| 686 Repeated String Match | repeat it often enough, then search |
:::

::: can I can …
- [ ] work out the borders of "aabaaab" on paper
- [ ] explain why KMP never goes back in the text
- [ ] move a rolling number by one letter
- [ ] write "from the middle outwards" with both kinds of middles
:::

::: quiz
Q: The borders of "aaaa"?
A: 0, 1, 2, 3.
Q: Why does `s in (s + s)[1:-1]` recognise a repeated piece?
A: Without the first and last letter, s can only be found in s + s if it fits onto itself, shifted. That's exactly when it consists of a repeated piece.
Q: In Rabin-Karp two numbers are the same. Are you finished?
A: No, compare the letters once. It could be a collision.
Q: Why does "from the middle outwards" need two kinds of middles?
A: Palindromes with an odd length have a letter in the middle (aba), those with an even length a gap (abba).
:::
