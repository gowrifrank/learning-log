# Data and honest tests
> "It worked!" is a story. "It worked in 43 of 50 fixed trials" is knowledge.

::: story The magic coin
A boy tells Tara: "My coin is magic. It always shows heads!" He throws it three times: heads, heads, heads.

"Throw it fifty times," says Tara. Twenty-six heads.

Three throws prove nothing. Three successful grasps do not either.
:::

## How sure is a success rate?

You test 20 times, and it works 18 times: 90%. But if you did it again, you might get 80% or 100%. The honest answer is a **range**. A good formula for this is the *Wilson interval*:

```python
import numpy as np
def wilson(good, n, z=1.96):
    p = good / n; m = 1 + z*z/n
    c = (p + z*z/(2*n)) / m; h = z * np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / m
    return c - h, c + h
for good, n in ((3, 3), (9, 10), (18, 20), (90, 100), (900, 1000)):
    lo, hi = wilson(good, n)
    print(f"{good:>4} of {n:<5} = {100*good/n:5.1f}%   really between {100*lo:4.1f}% and {100*hi:5.1f}%")
```
```out
   3 of 3     = 100.0%   really between 43.8% and 100.0%
   9 of 10    =  90.0%   really between 59.6% and  98.2%
  18 of 20    =  90.0%   really between 69.9% and  97.2%
  90 of 100   =  90.0%   really between 82.6% and  94.5%
 900 of 1000  =  90.0%   really between 88.0% and  91.7%
```

Three of three can still be a robot that fails more than half of the time! Learn this table by heart; it will save you from many false celebrations.

**Rule of three:** no failure in n tries means: the true failure rate is probably below **3/n**. 300 tries without a failure → below 1%. To promise "one failure in a million hours", testing alone can never be enough. You need design (chapter 51).

## Is B really better than A?

```python
rng = np.random.default_rng(0)
def chance_of_a_wrong_winner(pa, pb, n, tries=20000):
    a, b = rng.binomial(n, pa, tries), rng.binomial(n, pb, tries)
    return np.mean(a >= b)
print("B is truly better: 85% against 80%. How often does a test NOT show it?")
for n in (10, 50, 200, 1000): print(f"  {n:>4} trials each: {100 * chance_of_a_wrong_winner(.80, .85, n):4.1f}%")
```
```out
B is truly better: 85% against 80%. How often does a test NOT show it?
    10 trials each: 49.4%
    50 trials each: 29.6%
   200 trials each: 10.2%
  1000 trials each:  0.2%
```

With 10 trials each, a comparison is nearly a coin toss. Three tricks to get clear answers from fewer trials:

1. **Same starts for both** (pairs). Then only look at the scenes where the two differ.
2. **Measure more than yes/no**: time, distance to the goal, force, number of tries.
3. **Mix the order** (A, B, B, A …), so a warm motor or evening light does not help only one.

```python
n = 60
hard = rng.uniform(0, 1, n)                                  # how hard each starting scene is
a = hard + rng.normal(0, .03, n) < .80; b = hard + rng.normal(0, .03, n) < .87
only_a, only_b = np.sum(a & ~b), np.sum(~a & b)
print(f"A wins {a.sum()} of {n}, B wins {b.sum()} of {n}; only A: {only_a}, only B: {only_b}")
flips = only_a + only_b
from math import comb
p = sum(comb(flips, k) for k in range(max(only_a, only_b), flips + 1)) / 2**flips if flips else 1
print(f"chance to see this if both were equal: {100 * p:.1f}%")
```
```out
A wins 48 of 60, B wins 54 of 60; only A: 0, only B: 6
chance to see this if both were equal: 1.6%
```

## The rules of an honest test

1. **Write the rule before the test**: which scenes, how many, what counts as success, what number decides.
2. **Hold back** an exam set that nobody used while building.
3. **Open it once.** If you change the robot because of it, it becomes practice material, and you need a new one.
4. **Count everything.** Broken tries and strange ones too. Never "that one did not count" afterwards.
5. **Say the failures**, with pictures and a sorted list.
6. **Keep the evidence**: version of code and model, settings, seed, logs.

::: key
You are the person who is easiest to fool: you *want* it to work. The rules protect you from yourself.
:::

## Good data

| Question | Why |
|---|---|
| Does it cover what will happen? | a robot learns only what it sees |
| Are there duplicates in training and test? | the exam was in the exercise book |
| Split by **scene** or **day**, not by picture? | neighbouring video frames are nearly the same |
| Are the labels right? | look at 100 of them |
| Are the times in step? | camera and joints 80 ms apart → a wrong lesson |
| Do we know where it came from? | rights, privacy, faces |

Leaks are common, and they always look like success. When a result is surprisingly good, search for the leak before the champagne.

## The data flywheel

```flow
Robot works | logs everything interesting
Pick | failures, near-misses, unusual scenes
Label or simulate | rebuild the scene, make variations
Train | with the old and the new
Test | fixed exam + all old failures
~ better robot, new and rarer failures
```

The company with the fastest **wheel** wins, not the one with the largest pile. Every failure becomes a permanent test; the robot may never fail in the same way again without somebody noticing.

## Benchmarks, with care

Benchmarks (LIBERO, RoboCasa, SIMPLER and others) make methods comparable. But once everybody trains towards a benchmark, it measures how well one trains towards benchmarks. (*Goodhart's law: when a measure becomes a target, it stops being a good measure.*) Always add your own tests.

::: nv
**Isaac Lab-Arena** is an open framework to describe test scenes, robots and tasks as building blocks, and to measure policies in many simulated variations at once. Chapter 49 shows it together with OSMO, which runs such test series on many computers.
:::

::: job
**"Your policy has 95% success. Is it ready for customers?"** Ask back: how many trials, which scenes, who chose them, what happens in the 5%? Say the interval. Separate harmless failures (tries again) from harmful ones (drops glass, touches a person). Then the plan: fixed regression set, stress tests, pilot with a watching human, and a limit at which you stop. This answer separates engineers from fans.
:::

::: can
- I can say what 9 of 10 really means.
- I can compare two policies fairly.
- I can name the six rules of an honest test.
- I can explain the data flywheel.
:::

::: quiz
Q: 0 failures in 100 trials. What can you say about the failure rate?
A: Probably below about 3%.
Q: Why should both policies start from the same scenes?
A: Then the difficulty of the scenes cancels out, and the difference is easier to see.
Q: Why split video data by recording and not by frame?
A: Neighbouring frames are almost identical, so the test set would leak into training.
Q: You looked at the exam failures and repaired them. What is the exam set now?
A: Practice material. You need a new, unseen one.
Q: What does Goodhart's law say?
A: When a measure becomes the target, it stops being a good measure.
:::
