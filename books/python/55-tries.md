# Tries: the tree of letters
> How your phone knows what you want to type, before you've typed it.

::: story The list on the wall
Raju's regulars each have a nickname on the credit list: *ravi, raju, rani, radha, sam, sami.* There are 400 names by now. Bittu gets a call: "Hello, it's Ra…", crackle. The line goes dead.

"Who starts with *Ra*?" Bittu reads all 400 names. Meera draws a tree: from the top a path "r", from there "a", and there the paths fork: "v", "j", "n", "d". "Walk two steps, and everyone who starts with *Ra* hangs **below you**."
:::

This tree is called a **trie** (say "try", from re*trie*val). Each edge is a letter. A word isn't stored in one place: it's a **path**.

```svg
<svg viewBox="0 0 620 250" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="15">
<g stroke="#76b900" stroke-width="2" fill="none">
<path d="M310 30L180 80M310 30L460 80M180 80L180 130M180 130L60 180M180 130L140 180M180 130L220 180M180 130L300 180M460 80L460 130M460 130L460 180M460 180L520 225M60 180L60 225M140 180L140 225M220 180L220 225M300 180L300 225"/></g>
<g fill="#1a1a1a" stroke="#76b900" stroke-width="2">
<circle cx="310" cy="26" r="14"/><circle cx="180" cy="80" r="14"/><circle cx="460" cy="80" r="14"/><circle cx="180" cy="130" r="14"/><circle cx="460" cy="130" r="14"/>
<circle cx="60" cy="180" r="14"/><circle cx="140" cy="180" r="14"/><circle cx="220" cy="180" r="14"/><circle cx="300" cy="180" r="14"/></g>
<g fill="#76b900" stroke="#76b900" stroke-width="2">
<circle cx="460" cy="180" r="14"/><circle cx="60" cy="227" r="14"/><circle cx="140" cy="227" r="14"/><circle cx="220" cy="227" r="14"/><circle cx="300" cy="227" r="14"/><circle cx="520" cy="227" r="14"/></g>
<g fill="#ffffff" text-anchor="middle"><text x="180" y="85">r</text><text x="460" y="85">s</text><text x="180" y="135">a</text><text x="460" y="135">a</text><text x="60" y="185">v</text><text x="140" y="185">j</text><text x="220" y="185">n</text><text x="300" y="185">d…</text></g>
<g fill="#111111" text-anchor="middle"><text x="460" y="185">m</text><text x="60" y="232">i</text><text x="140" y="232">u</text><text x="220" y="232">i</text><text x="300" y="232">a</text><text x="520" y="232">i</text></g>
</svg>
```

A green circle means: **a word ends here.** Without this sign you wouldn't know that *sam* is a word of its own and not only the beginning of *sami*.

## A trie in ten lines

```python
class Trie:
    def __init__(self): self.root = {}
    def add(self, word):
        node = self.root
        for c in word: node = node.setdefault(c, {})     # go down; build the path if it's missing
        node["."] = word                                 # a word ends here
    def walk(self, start):
        node = self.root
        for c in start:
            if c not in node: return None
            node = node[c]
        return node

t = Trie()
for w in "ravi raju rani radha sam sami".split(): t.add(w)
print("." in t.walk("sam"), "." in t.walk("sa"), t.walk("x"))
```
```out
True False None
```

A node is only a dictionary: letter → next node. That's enough in Python. In other languages (and on LeetCode) you'll also see an array with 26 places per node.

## Who starts with "ra"?

Walk down, then collect everything below:

```python
def everyone(node):
    for key, below in sorted(node.items()):
        if key == ".": yield below
        else: yield from everyone(below)

print(list(everyone(t.walk("ra"))))
print(list(everyone(t.walk("sam"))))
```
```out
['radha', 'raju', 'rani', 'ravi']
['sam', 'sami']
```

| What | Trie | `set` of words |
|---|---|---|
| is the word there? (L letters) | O(L) | O(L) |
| does **any** word start like this? | **O(L)** | O(all words) |
| all words with this beginning | O(L + result) | O(all words) |
| in alphabetical order | for free | sort |
| memory | large | small |

So a trie doesn't win at "is it in there?". It wins at **beginnings**.

::: tip Often a sorted list is enough
All words with the same beginning stand next to each other in a sorted list. `bisect` finds the first one, then you read on until it no longer fits. For a list that rarely changes that's shorter, smaller and in Python usually faster.
:::

```python
from bisect import bisect_left
names = sorted("ravi raju rani radha sam sami".split())
i = bisect_left(names, "ra"); j = bisect_left(names, "ra\uffff")
print(names[i:j])
```
```out
['radha', 'raju', 'rani', 'ravi']
```

## The dot that means anything

*LeetCode 211: add words. Search with dots, a dot stands for any letter.* With a set you're lost. In the trie the search simply forks at the dot:

```python
def fits(node, pattern, i=0):
    if i == len(pattern): return "." in node
    c = pattern[i]
    if c == "?": return any(fits(below, pattern, i + 1) for key, below in node.items() if key != ".")
    return c in node and fits(node[c], pattern, i + 1)

print(fits(t.root, "ra?i"), fits(t.root, "?am"), fits(t.root, "ra?"), fits(t.root, "????i"))
```
```out
True True False False
```

(We write `?` instead of the dot, because the dot is already our end sign.)

## Searching for many words at once

*A grid of letters. Which of 1,000 words are hidden in it?* Searching for each word on its own means 1,000 walks through the grid. With a trie you walk **once** and take all words along at the same time. As soon as no word starts like that, you turn around.

```python
def find_words(grid, words):
    t, found = Trie(), []
    for w in words: t.add(w)
    def go(r, c, node):
        if not (0 <= r < len(grid) and 0 <= c < len(grid[0])): return
        letter = grid[r][c]
        if letter not in node: return                    # no word goes on like this
        node = node[letter]
        if "." in node: found.append(node.pop("."))      # found: don't report it twice
        grid[r][c] = "#"                                 # I'm standing here, don't step on it again
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)): go(r + dr, c + dc, node)
        grid[r][c] = letter                              # and put it back
    for r in range(len(grid)):
        for c in range(len(grid[0])): go(r, c, t.root)
    return found

grid = [list("oaan"), list("etae"), list("ihkr"), list("iflv")]
print(find_words(grid, ["oath", "pea", "eat", "rain", "hi"]))
```
```out
['oath', 'eat', 'hi']
```

"Mark it, go on, put it back" is called **backtracking**. That's the next chapter.

## A trie of ones and zeros

Letters can also be bits. Take numbers as words of 0 and 1, from the largest place to the smallest. *Which two numbers give the largest XOR?* (XOR, `^`: a 1 wherever the two differ; more in chapter 59.) For each number, walk down and always try to go the **opposite** way:

```python
def largest_xor(nums, bits=5):
    root = {}
    for x in nums:
        node = root
        for b in range(bits - 1, -1, -1): node = node.setdefault(x >> b & 1, {})
    best = 0
    for x in nums:
        node, got = root, 0
        for b in range(bits - 1, -1, -1):
            want = 1 - (x >> b & 1)                      # the opposite would be best
            if want in node: got |= 1 << b; node = node[want]
            else: node = node[1 - want]
        best = max(best, got)
    return best

print(largest_xor([3, 10, 5, 25, 2, 8]), 5 ^ 25)
```
```out
28 28
```

## Where you'll meet tries

- **Autocomplete** on phones, in search boxes and in your editor
- **Routers:** they look for the longest matching beginning of an IP address
- **Language models:** the tokenizer cuts text into pieces and looks for the longest piece that matches
- **Spell checkers** and word games

::: warn What goes wrong
- **Forgetting the end sign.** Then `search("ra")` says True although nobody is called that.
- **Memory.** 100,000 words can turn into half a million small dictionaries. If you only ask "is it in there?", take a `set`.
- **Deleting** is fiddly: you may only remove nodes that no other word needs.
:::

::: job In the interview
Key words: **"prefix"**, **"starts with"**, **"autocomplete"**, **"many words at once"**.

| Problem | Idea |
|---|---|
| 208 Implement Trie | the class from above |
| 211 Add and Search Words | fork at the dot |
| 14 Longest Common Prefix | walk down while there's only one path (or simply compare min and max) |
| 648 Replace Words | stop at the first end sign |
| 677 Map Sum Pairs | write a sum into every node |
| 1268 Search Suggestions System | trie, or sorting + bisect |
| 212 Word Search II | trie + backtracking |
| 421 Maximum XOR of Two Numbers | trie of bits |
| 472 Concatenated Words | trie or set + DP |
:::

::: can I can …
- [ ] draw a trie for five words, with end signs
- [ ] write `add` and `walk` by heart
- [ ] say when a set is better, and when a sorted list is
- [ ] explain why one trie finds a thousand words in a single walk
:::

::: quiz
Q: How long does it take to check whether *any* of 1,000,000 words starts with "pyt"?
A: Three steps. The number of words doesn't matter, only the length of the beginning.
Q: Why do you need the end sign?
A: Because one word can be the beginning of another: *sam* and *sami*. The path alone doesn't tell you whether a word stops there.
Q: You only ask "is this word in the list?". Trie or set?
A: Set. Just as fast, far less memory, one line.
Q: In `find_words`: what does `node.pop(".")` do, apart from reading the word?
A: It removes the end sign, so the same word is not reported twice if it's hidden in the grid twice.
:::
