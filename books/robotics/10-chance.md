# Chance: being unsure, in a clever way
> A robot that says "I am 70% sure" is safer than one that is always sure.

::: story The umbrella
Grandfather looks at the sky: "It will rain, seven times out of ten." He takes the umbrella.

Tara: "But it may stay dry! Then you carried it for nothing."

"Yes," he says. "But a wet radio costs more than a tired arm." He did two things: he said **how likely** it is, and he thought about **what each mistake costs**. That is decision making under uncertainty, and a self-driving car does it a hundred times each second.
:::

## Probability in four sentences

- A probability is a number from **0** (never) to **1** (always).
- All possibilities together make 1.
- **And** (independent things): multiply. Two dice both six: 1/6 × 1/6.
- **Not**: one minus it.

```python
p_foot, p_balance = 0.99, 0.97                  # a robot dog on one stair: foot lands well, body stays up
one = p_foot * p_balance
print(f"one stair works: {one:.3f}")
print(f"a staircase of 14 works: {one ** 14:.2f}")
need = 0.95 ** (1 / 28)
print(f"for 95% over 14 stairs, each of the 28 things must work {100 * need:.1f}% of the time")
```
```out
one stair works: 0.960
a staircase of 14 works: 0.57
for 95% over 14 stairs, each of the 28 things must work 99.8% of the time
```

::: key The cruel multiplication
96% for one stair sounds excellent. Over a whole staircase the robot dog still falls almost every second time. **Long tasks need very good single steps, or the ability to notice a mistake and try again.** Keep this in mind when you see a video of a robot doing one thing once.
:::

## The bell curve

Many small random mistakes added together make a **bell curve** (normal or Gaussian distribution). Two numbers describe it: the **mean** μ (the middle) and the **standard deviation** σ (the width).

```bars
within 1σ | 68 | 68 of 100
within 2σ | 95 | 95 of 100
within 3σ | 99.7 | 997 of 1,000
```

```python
import numpy as np
rng = np.random.default_rng(0)
stops = rng.normal(0.0, 4.0, 100_000)           # a drone that lands with σ = 4 cm
for limit in (4, 8, 10, 12):
    print(f"closer than {limit:>2} cm: {100 * np.mean(np.abs(stops) < limit):.1f}%")
```
```out
closer than  4 cm: 68.4%
closer than  8 cm: 95.5%
closer than 10 cm: 98.7%
closer than 12 cm: 99.7%
```

If the landing pad allows *10 cm* of error, a drone with σ = 4 cm misses it about once in eighty times. With σ = 3 cm it is about once in a thousand. **A small improvement in width is a huge improvement in failures.**

## Bayes: how to change your mind

::: story The lost key
Tara lost her key. She thinks: 60% in the bag, 40% in the jacket. She searches the bag for a minute and does not find it. She does not say "it is certainly in the jacket", because she sometimes misses things in the deep bag: when it is there, she finds it 80% of the time.

How sure should she be now?
:::

```formula
new belief ∝ old belief × how well it explains what I saw
```

```python
belief = {"bag": 0.60, "jacket": 0.40}
explains = {"bag": 0.20, "jacket": 1.00}        # chance of "not found in the bag" in each case
raw = {k: belief[k] * explains[k] for k in belief}
total = sum(raw.values())
for k in raw:
    print(f"{k:7s} before {belief[k]:.2f}  after {raw[k] / total:.2f}")
```
```out
bag     before 0.60  after 0.23
jacket  before 0.40  after 0.77
```

This rule, **Bayes' rule**, is how a robot finds out where it is, how it follows a person behind a pillar, and how a spam filter works. Two parts: the **prior** (what I believed) and the **likelihood** (how well it explains the new evidence).

## A robot in a corridor

A corridor has 10 places. Doors are at 1, 4 and 6. Bolt does not know where it stands. Its door sensor is right 9 times out of 10.

```python
doors = np.zeros(10); doors[[1, 4, 6]] = 1
belief = np.full(10, 0.1)                       # "I have no idea"

def look(belief, sees_door):
    p = np.where(doors == sees_door, 0.9, 0.1)
    b = belief * p
    return b / b.sum()
def drive_one(belief):                          # usually one step, sometimes the wheels slip
    return 0.9 * np.roll(belief, 1) + 0.1 * belief

show = lambda b: " ".join(f"{100 * x:3.0f}" for x in b)
belief = look(belief, 1);                      print("sees a door :", show(belief))
for _ in range(3): belief = drive_one(belief)
print("drives 3    :", show(belief))
belief = look(belief, 1);                      print("a door again:", show(belief))
```
```out
sees a door :   3  26   3   3  26   3  26   3   3   3
drives 3    :   3   3   4   9  20   4   9  21   9  20
a door again:   1   8   1   2  51   1  22   6   2   6
```

After one door there are three possible places. After driving three steps and seeing a door again, one place stands out: door 4, because only from door 1 there is another door exactly three steps further. The robot *thought* like a detective. In chapter 24 this becomes the Kalman filter and the particle filter.

Notice what driving did: the belief became **wider**, because of slipping. Moving makes a robot less sure. Looking makes it more sure. This breathing, *wider, narrower, wider, narrower*, is the rhythm of every mobile robot.

## How many tests are enough?

Your new policy works 9 times out of 10. The old one worked 8 out of 10. Better? Let us ask chance:

```python
wins = 0
for _ in range(20_000):                         # two robots that are EXACTLY equal, both 85%
    a, b = rng.binomial(10, 0.85, 2)
    wins += (a > b)
print(f"equal robots, 10 tests each: one looks better {100 * wins / 20_000:.0f}% of the time")
for n in (10, 100, 1000):
    print(f"{n:>4} tests: the success rate is known to about ±{100 * 1.96 * np.sqrt(.85 * .15 / n):.0f} points")
```
```out
equal robots, 10 tests each: one looks better 37% of the time
  10 tests: the success rate is known to about ±22 points
 100 tests: the success rate is known to about ±7 points
1000 tests: the success rate is known to about ±2 points
```

With ten tests you mostly measure luck. Read this twice. It is the difference between a demo and engineering (chapter 35 goes deeper).

::: warn Expected value is not the whole story
"On average the robot arm stays 5 cm away from the person." On average! Safety looks at the worst cases, the thin tail of the bell, not at the middle.
:::

::: job
**"Your grasp success went from 85% to 88%. Do you ship it?"** Ask how many trials. With 100 trials the uncertainty is about ±7 points, so this may be luck. Offer a plan: the same scenes for both versions, enough trials, report a confidence interval, and look at the failures one by one, because a new kind of failure can be worse than a lower rate.
:::

::: can
- I can calculate the chance that a long chain of steps works.
- I can explain mean, standard deviation, and why 3σ matters.
- I can use Bayes' rule on the lost key.
- I can say why ten tests prove almost nothing.
:::

::: quiz
Q: Each of 5 steps works 90% of the time. All together?
A: 0.9 to the power of 5, about 59%.
Q: What are the prior and the likelihood?
A: The prior is what I believed before. The likelihood says how well each possibility explains what I have just seen.
Q: Does driving make the robot more or less sure of its place?
A: Less sure, because movement is never exact. Looking makes it more sure.
Q: σ is 2 mm. How often is the error larger than 6 mm?
A: Outside 3σ: about 3 times in 1,000.
Q: Version A: 47 of 50. Version B: 45 of 50. Which is better?
A: You cannot say. The difference is far inside the range of luck.
:::
