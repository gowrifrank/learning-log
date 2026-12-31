# The interview: thinking out loud
> Forty-five minutes, one problem, one person listening. What do they really want to see?

::: story The new helper
Raju needs a new helper and has invited two. Both are to make a chai they've never made before.

The first works in silence. After ten minutes there's a cup on the counter. It tastes strange, and nobody knows why.

The second says: "With or without sugar? Right. I'll start with the simple recipe, then I'll see. Hm, too thin. That's because of the milk, I'll take less water." Her chai isn't perfect either.

"Who gets the job?" asks Raju. Meera doesn't have to think for long.
:::

The interviewer doesn't buy your solution. They already have it. They want to find out: **what would it be like to solve problems with you every day?**

## What's being judged

| What | How it shows |
|---|---|
| Understanding | you ask before you write |
| Problem solving | from a simple idea to a better one, with reasons |
| Code | it runs, it's readable, the names are right |
| Checking | you find your own mistakes |
| Communication | they always know where you are |

Only one of these five is "the solution". That's good news: you can do a lot right even if you don't finish.

## The 45 minutes

| Minutes | You do | You say, for example |
|---|---|---|
| 0–5 | understand, ask, an example | "Can the list be empty? Are there negative numbers? How large is n?" |
| 5–8 | the simple solution, only in words | "All pairs would be n². That's surely right, but slow." |
| 8–15 | improve, agree | "We search for the same thing over and over. With a dict it would be n. Shall I write that?" |
| 15–32 | write | "I'll write the helper function later and assume it exists." |
| 32–40 | test by hand | "I'll follow my example: left is 0, right is 4 …" |
| 40–45 | cost, questions | "Time n, memory n. If memory were tight, I'd sort: n log n, but no dict." |

::: key The most important sentence
**"Shall I write that?"** Before the first line. If your idea is wrong, you find out now, and not after 20 minutes.
:::

## Questions that are always good

- Can the input be empty? Only one element?
- Can values occur twice? Be negative?
- Is it sorted?
- May I change the input?
- What should happen if there's no solution?
- If there are several: any one, or a particular one?
- Does everything fit into memory?

Two or three of them, the ones that matter here. Not all of them like a form.

## An interview, word by word

*Problem: "Given a text, find the length of the longest piece without repeated letters."* (3)

> **You:** For "abcabcbb" that would be "abc", so 3? And the empty text gives 0?
>
> **She:** Exactly.
>
> **You:** Only small letters, or any characters?
>
> **She:** Any.
>
> **You:** The simple way: every beginning, go on until a letter repeats. That's n² in the worst case. What's wasted: when I hit a repetition, I start again from scratch, although I know the middle has no repetitions. So I could keep a window. The right end walks on. When a letter is already in it, the left end jumps to just behind its old place. For that I remember in a dict where I last saw each letter. Each end only ever moves forwards, so O(n). Shall I write that?
>
> **She:** Please do.

```python
def longest_unique(s: str) -> int:
    last_seen: dict[str, int] = {}
    left = best = 0
    for right, letter in enumerate(s):
        if last_seen.get(letter, -1) >= left:                  # only if it's inside the window
            left = last_seen[letter] + 1
        last_seen[letter] = right
        best = max(best, right - left + 1)
    return best
```

> **You:** I'll test with "abba". a: window a, best 1. b: ab, best 2. b again: last seen at 1, left becomes 2, window b. a: last seen at 0, that's *left of* the window, so left stays 2, window ba, 2. Right. If I had left out the comparison `>= left`, the window would have jumped back here.

```python
for s in ("abcabcbb", "abba", "", "z", "दूध चाय"): print(repr(s), longest_unique(s), end="   ")
```
```out
'abcabcbb' 3   'abba' 2   '' 0   'z' 1   'दूध चाय' 7
```

> **She:** And the memory?
>
> **You:** As much as there are different characters. With small letters, 26 at most, so constant.

Notice: "abba" is no accident. Choose the test that hurts **your** solution, not the one from the problem.

## When you're stuck

It happens to everybody. Silence is the only mistake.

| Say this | Why it helps |
|---|---|
| "Let me try a smaller example." | your hands are busy, your head gets free |
| "What I'd need here is the smallest one, quickly … so a heap?" | naming what's missing often finds it |
| "I'll write the slow version first, then improve it." | something that runs beats something half-finished |
| "I'm stuck here: I don't know how to … Is there a direction you'd look in?" | asking for a hint is allowed, and a hint well used counts for you |

And if you get a hint: **take it**. It's not a trap. "Ah, if it's sorted, then …" is exactly what they want to hear.

::: warn Five ways to lose a good solution
1. Writing immediately, without a word.
2. Saying "that's easy".
3. Defending a mistake instead of looking at it.
4. Names like `x2`, `tmp`, `arr3`.
5. "Finished!", without having tried an example.
:::

## Python in the interview

You may use the standard library. Say it out loud, and know what it costs.

| Handy | Cost | They may ask |
|---|---|---|
| `Counter(s)`, `defaultdict(list)` | n | how does a dict work inside? (chapter 42) |
| `sorted(a, key=…)` | n log n | is it stable? (yes, chapter 50) |
| `heapq` | log n per step | how do you get a max-heap? (minus signs) |
| `bisect` | log n | write it yourself, please (chapter 51) |
| `deque` | 1 at both ends | why not `list.pop(0)`? (n) |
| `@cache` | – | how much memory? Recursion depth? |
| `a[::-1]`, `a[i:j]` | length of the piece | a slice inside a loop is a hidden n |

## Questions about Python itself

Say each answer out loud in two sentences. If you can't, the chapter is next to it.

| Question | The heart of the answer | Ch. |
|---|---|---|
| list or tuple? | changeable or not; only the tuple can be a dict key | 11 |
| `is` or `==`? | same thing or same value | 10, 31 |
| What happens with `def f(x, box=[])`? | the list is made only once and lives on | 15 |
| What does a decorator do? | takes a function, returns a new one | 25 |
| Why generators? | one at a time, hardly any memory | 24 |
| What does the GIL do? | only one thread at a time runs Python; waiting is fine, calculating isn't | 32 |
| threads, processes, asyncio? | waiting, calculating, waiting for very many | 32 |
| Shallow or deep copy? | only the outer box, or everything inside, too | 10 |
| Why is NumPy so fast? | one kind of number, side by side, the loop in C | 34 |
| `with`: what's it for? | tidies up, even when there's an error | 26 |

## The other half: tell me about yourself

There's nearly always a part about you. Prepare **five true stories**, each about two minutes, in this form:

```flow
Situation | where were you, what was at stake?
Task | what was yours to do?
Action | what did YOU do? The longest part
Result | what came out, in a number if possible
Learnt | what would you do differently today?
```

One each about: something you built, a mistake, a quarrel about the matter, something you had to learn quickly, something that was taken out of your hands. With these five you can answer almost anything. And they must be **true**: the second question always goes deeper.

## The last week

| Day | What |
|---|---|
| −7 to −3 | two problems a day out loud, with a clock; one of them an old one |
| −2 | read the notebook of mistakes, all five stories out loud |
| −1 | only easy ones. Test camera, microphone, editor. Sleep |
| 0 | eat something, water next to you, paper and pen. One easy problem as a warm-up |

::: tip Practise out loud, from now on
Talking while thinking is a skill of its own, and nobody has it from birth. Explain every problem to a friend, the wall, a rubber duck or your phone's recorder. Listening to it later is unpleasant and helps more than ten new problems.
:::

::: say A sentence for the end
"What would I be working on in the first three months, and how would we both see that it went well?" It's a real question, and the answer tells you a lot.
:::

## If it's a no

It often is, even for very good people. A bad day, an unlucky problem, another candidate. Write down the same evening: what was asked, where did I get stuck, which sign did I miss? Put it into your notebook. Then the interview was the most expensive lesson you ever got for free.

::: can I can …
- divide the 45 minutes
- ask three good questions for any problem
- talk for two minutes while writing, without a gap
- choose a test that would break my own solution
- tell five true stories in two minutes each
:::

::: quiz
Q: You already know the problem from practising. What do you do?
A: Say so. Honesty counts, and usually you get another one. Playing surprised gets noticed.
Q: You've got 10 minutes left, and the fast solution isn't finished.
A: Say where you are, write the slow one cleanly or finish the middle, and explain the rest in words.
Q: She asks: "Are you sure?" What does that mean?
A: Nothing for certain. Take an example, follow the code and look. Neither give in at once nor stubbornly insist.
Q: Which test do you take for "longest piece without repetition"?
A: One in which an old letter lies to the left of the window, like "abba".
Q: What do you ask before the first line of code?
A: "Shall I write that?"
:::
