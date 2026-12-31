# Your own path to expert
> Not talent, but a small daily machine: read, build, explain, come back.

::: story The two gardeners
Two neighbours get the same seeds. One waters on the first Saturday for ten hours. Then he is tired and does not come again.

The other comes each morning for half an hour. She pulls out one weed, waters, looks.

In August people ask her for her secret. "I have no secret," she says. "I have a *when*."
:::

## Why you forget, and the trick against it

After a day a good part of what you learned is gone. This is normal and not your fault. But each time you call it back *shortly before* it is lost, it stays longer. That's called **spaced repetition**.

```python
def memory(review_days, until=180, first=1.6):
    """strength = days until half is left. Each good repetition multiplies it, a late one less, a too early one hardly"""
    strength, last, known = first, 0, []
    for d in range(1, until + 1):
        r = 1 / (1 + (d - last) / strength)
        known.append(r)
        if d in review_days: strength *= 1 + 2.2 * (1 - r) * (1 if r > .35 else .6) + .15; last = d
    return known
plans = {"never again":                 [],
         "six times in the first week": [1, 2, 3, 4, 5, 6],
         "days 1 3 7 16 35 80":         [1, 3, 7, 16, 35, 80]}
print("what is still there after ...    7 days   30 days   90 days   180 days")
for name, days in plans.items():
    m = memory(days); print(f"{name:30s}" + "".join(f"{100 * m[d - 1]:8.0f}%" for d in (7, 30, 90, 180)))
```
```out
what is still there after ...    7 days   30 days   90 days   180 days
never again                         19%       5%       2%       1%
six times in the first week         95%      44%      19%      10%
days 1 3 7 16 35 80                 61%      65%      92%      54%
```

Both learners in the last two lines repeated **six times**. In the first week the hard worker is far ahead, 95 against 61%. After half a year it is the other way round: 10 against 54%. The same work, only at other times.

The formula is a simple model, but the effect is one of the best tested facts about learning.

**What to do with this:** after each chapter make three to five cards. Question on the front, answer on the back. The "I can ..." lists and quizzes of this book are ready-made cards. Come back after 1, 3, 7, 16, 35 and 80 days.

## The day, the week, the month

| | What | Time |
|---|---|---|
| **Each day** | 10 min cards · 30 min read · 45 min build · 5 min write down what I learned | 1 ½ hours |
| **Each week** | one small thing that works · explain one idea out loud · one paper, pass 1 | + 2 hours |
| **Each month** | one thing to show (film, page, code) · look at the T from chapter 71 | + 1 hour |
| **Every three months** | one real project from chapter 70 | instead of reading |

The most important line is **build**. If you have only twenty minutes, build for fifteen and write for five.

::: key The rule of two hours
Stuck? Search and try for up to two hours, and write down what you tried. Then ask: a friend, a forum, an AI. Less than two hours: you learn nothing. More than two days: you lose the joy.
:::

## Three routes through this book

Everybody reads chapters 0 to 10 and 35. Then choose:

| Weeks | **Route A: builder of worlds** (simulation) | **Route B: teacher of robots** (learning) | **Route C: mover** (control, software) |
|---|---|---|---|
| 1 to 6 | 1 to 10 with small Python programs | the same | the same |
| 7 to 12 | 11, 12, 22, 26 to 28 | 11, 12, 15, 29, 30 | 11 to 18 |
| 13 to 20 | 36 to 42: USD, Omniverse, Isaac Sim | 31 to 34, 43 | 20, 21, 24 to 28 |
| 21 to 28 | 41, 43, 49, 50; synthetic data | 47, 48, 52 to 57 | 44, 45, 46, 51 |
| 29 to 36 | projects 17, 19, 28 | projects 7, 21, 23 | projects 9, 25, 26 |
| 37 to 44 | robots of your choice from 52 to 69 | the same | the same |
| 45 to 52 | one big project, 70 to 74 | the same | the same |

A year at 1 ½ hours per day is more than 500 hours. Nobody is a master after that. But you can build things that most people only know from films, and you know how to go on alone. Real expertise takes several years of real problems, and the good news is that they are the nicest part.

## How to know that you have understood

Reading again *feels* like learning. It is the weakest method. Five honest tests:

| Level | Test |
|---|---|
| 1 | I recognise the word. |
| 2 | I can explain it to a ten-year-old. |
| 3 | I can build it from an empty file. |
| 4 | I can say when it does **not** work. |
| 5 | I can repair somebody else's version. |

For the foundations (chapters 6 to 18 and 29 to 32) aim at level 3 or 4. For the rest level 2 is enough until you need it.

::: warn Three swamps
**Collecting courses.** Ten started, none finished. One at a time. · **Installing instead of learning.** If an installation takes more than an evening, take a ready container or a cloud computer. · **Comparing yourself.** On the internet you see the best day of ten thousand people. Compare yourself with yourself three months ago; that is what the diary is for.
:::

## When it gets hard

It will. There is a month in which nothing works and everybody else seems faster. Do three things then: go **back** to something that worked, and make it a bit nicer. Make the next step **so small that it's silly** ("only open the file and write one line"). And tell somebody. A learning partner whom you ring every Sunday is worth more than any app.

::: try Your *when*
Not "I will learn more". Write: "**After** breakfast, **at** the kitchen table, I do 10 minutes of cards and 45 minutes of building." Hang it up. Make a cross in a calendar for each day. Never miss twice in a row: one missed day is an accident, two are a new habit.
:::

::: nv Free learning paths to go with the book
[NVIDIA's Physical AI learning pages](https://docs.nvidia.com/learning/physical-ai/) have step-by-step courses for OpenUSD, Isaac Sim, Isaac Lab and a small real arm. The documentation of [Isaac Lab](https://isaac-sim.github.io/IsaacLab/) and [Newton](https://github.com/newton-physics/newton) has tutorials that run directly. Do one course at the same time as the matching chapters (36 to 50), not all together.
:::

::: job
**"How do you learn new things?"** Tell the last example, with dates: "In March I did not know ROS 2. I built a small robot that finds the kitchen, in three weeks, wrote down 14 errors, and today two people use my notes." This shows more than a list of courses.
:::

::: can
- I can explain why repeating on days 1, 3, 7, 16, 35 and 80 beats six times in a week.
- I have a *when* and a place.
- I have chosen a route and my first project.
- I can say on which of the five levels I know a topic.
:::

::: quiz
Q: You have read a chapter three times and it feels easy. Do you know it?
A: Unknown. Close the book and explain it or build it from an empty file.
Q: Why should a repetition come "shortly before you forget"?
A: Then the effort to remember is big and the memory gets stronger. Too early it is only pleasant.
Q: You have twenty minutes today. What do you do?
A: Fifteen minutes build something tiny, five minutes write. Do not skip the day.
Q: You are stuck for two days. What went wrong?
A: You asked too late. After about two hours of honest trying, ask, and show what you have tried.
:::
