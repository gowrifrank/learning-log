# Swarms: many small ones, no boss
> Birds, ants, and a hundred robots that agree without a meeting.

::: story The clapping hall
After the school play everybody claps, wildly, like rain. Then something strange happens. Without a sign, without a leader, the whole hall claps *together*: clap, clap, clap.

"Who started that?" asks Tara.

"Nobody," says grandfather. "Everybody listened to the neighbours and came a little closer to their beat. That's all. Four hundred people, one simple rule."
:::

## The idea

One robot can break. One hundred small ones can lose ten and carry on. But who steers a hundred robots? If one computer must know everything, it becomes the weak point, and the radio becomes full.

The answer of nature: **each one follows simple rules and looks only at its neighbours.** The big pattern comes by itself. This is called **emergence**.

| | One boss (centralised) | No boss (decentralised) |
|---|---|---|
| Plan | the best one, if the boss knows everything | good, not perfect |
| Boss breaks | everything stops | there is none |
| 10 → 1,000 robots | gets hard | the same rule |
| Find a mistake | easy | hard: "why did *the group* do that?" |

Most real systems are a mixture: a fleet manager gives out jobs, robots avoid each other on their own (chapter 61).

## Three rules make a flock

In 1986 Craig Reynolds wanted birds for a film. He did not draw paths. He gave each bird, which he called a *boid*, three wishes:

1. **Keep apart:** not too close to a neighbour.
2. **Fly along:** the same direction as the neighbours.
3. **Stay together:** toward the middle of the neighbours.

```python
import numpy as np
def flock(rules, n=60, steps=400, dt=.05, seed=2):
    rng = np.random.default_rng(seed)
    p, a = rng.uniform(0, 12, (n, 2)), rng.uniform(0, 2 * np.pi, n)
    v = np.stack([np.cos(a), np.sin(a)], 1)
    for _ in range(steps):
        d = p[None] - p[:, None]                                 # arrow from each one to every other
        r = np.linalg.norm(d, axis=2) + np.eye(n) * 99
        near = (r < 3.0)[..., None]                              # it sees only 3 m
        count = np.maximum(near.sum(1), 1)
        apart = -(d / r[..., None]**2 * (r < 1.0)[..., None]).sum(1)
        along = (v[None] * near).sum(1) / count - v * (near.sum(1) > 0)
        close = (d * near).sum(1) / count
        v = v + dt * (rules[0] * apart + rules[1] * along + rules[2] * close)
        v /= np.linalg.norm(v, axis=1, keepdims=True)            # always the same speed
        p = p + v * dt
    d = np.linalg.norm(p[None] - p[:, None], axis=2) + np.eye(n) * 99
    return np.linalg.norm(v.mean(0)), np.median(d.min(1)), np.linalg.norm(p - p.mean(0), axis=1).mean()
print("                    same direction   next neighbour   size of the group")
for name, rules in (("no rules", (0, 0, 0)), ("only together", (0, 0, .6)), ("only along", (0, 2, 0)), ("all three", (1.5, 2, .6))):
    o, s, g = flock(rules)
    print(f"{name:18s} {100 * o:9.0f}%  {s:13.2f} m  {g:15.1f} m")
```
```out
                    same direction   next neighbour   size of the group
no rules                   4%           2.34 m             19.9 m
only together             15%           0.58 m              4.6 m
only along                59%           0.75 m             14.4 m
all three                 97%           0.99 m              6.2 m
```

"Same direction" is 100% when all fly the same way and near 0% when everybody goes elsewhere. No line of the program says "form a flock".

## Agreeing without a meeting

Ten robots measure the temperature, each a bit wrong. They want the average, but each can talk only to its neighbours. The recipe is the clapping hall:

*Move a little toward what your neighbours think. Repeat.*

```formula
my number ← my number + step · ( sum of all differences to my neighbours )
```

This is called **consensus**. The amazing part: when everybody does this, all end at the exact average of the beginning, although nobody ever knew all the numbers.

```python
rng = np.random.default_rng(7)
n = 10
ring  = np.array([[1 if (i - j) % n in (1, n - 1) else 0 for j in range(n)] for i in range(n)])
short = ring.copy(); short[0, 5] = short[5, 0] = short[2, 7] = short[7, 2] = 1   # two extra friendships
everybody = 1 - np.eye(n, dtype=int)
start = 20 + rng.normal(0, 2, n)
print(f"true average {start.mean():.3f}, first opinions from {start.min():.1f} to {start.max():.1f}")
for name, W in (("a ring", ring), ("ring + 2 short cuts", short), ("everybody with everybody", everybody)):
    x, L = start.copy(), np.diag(W.sum(1)) - W                   # L is called the graph Laplacian
    step, k = 0.9 / W.sum(1).max(), 0
    step = min(step, 1 / n) if name.startswith("every") else step / 2
    while np.ptp(x) > .01: x = x - step * (L @ x); k += 1
    print(f"{name:26s} agreed on {x.mean():.3f} after {k:3d} rounds; quickness number {np.linalg.eigvalsh(L)[1]:.2f}")
```
```out
true average 19.595, first opinions from 18.0 to 22.7
a ring                     agreed on 19.595 after  56 rounds; quickness number 0.38
ring + 2 short cuts        agreed on 19.595 after  42 rounds; quickness number 0.70
everybody with everybody   agreed on 19.595 after   1 rounds; quickness number 10.00
```

*Who* talks to *whom* decides how quickly they agree. The second smallest eigenvalue of the matrix L measures it; it is zero exactly when the group has fallen into two parts that no longer hear each other. Only two short cuts save a quarter of the rounds. One friend at the other end of the town makes news travel faster, too.

With the same rule robots agree on a **direction** (then it is a flock), on a **time** (synchronised clocks), or on a **place** (they meet). And if each keeps a wished *distance* from the agreed point, they fly in a **formation**.

## Who takes which job?

Five robots, five parcels. Who takes what? If each robot in turn grabs the nearest one, the last robot gets the leftover at the other end of the hall.

An **auction** works without a boss: every robot calls its price (the way to the parcel). Robots that want the same parcel raise their bids until each has one. Let us compare grabbing with the best possible answer:

```python
from itertools import permutations
rng = np.random.default_rng(5)
def grab(C):
    free, total = set(range(len(C))), 0
    for i in range(len(C)):
        j = min(free, key=lambda j: C[i, j]); free.remove(j); total += C[i, j]
    return total
def auction(C, eps=.01):
    n = len(C); price, owner, todo, calls = np.zeros(n), [None] * n, list(range(n)), 0
    while todo:
        i = todo.pop(); value = -C[i] - price; calls += 1
        j = int(np.argmax(value)); best = value[j]; second = np.partition(value, -2)[-2]
        price[j] += best - second + eps                          # pay just enough to beat the second choice
        if owner[j] is not None: todo.append(owner[j])           # the old owner must look again
        owner[j] = i
    return sum(C[i, j] for j, i in enumerate(owner)), calls
g, a, b, calls = [], [], [], []
for _ in range(200):
    R, P = rng.uniform(0, 50, (6, 2)), rng.uniform(0, 50, (6, 2))
    C = np.linalg.norm(R[:, None] - P[None], axis=2)
    g.append(grab(C)); t, k = auction(C); a.append(t); calls.append(k)
    b.append(min(sum(C[i, p[i]] for i in range(6)) for p in permutations(range(6))))
print(f"grab the nearest: {np.mean(g):6.1f} m   auction: {np.mean(a):6.1f} m   best of all 720 ways: {np.mean(b):6.1f} m")
print(f"grabbing wastes {100 * (np.mean(g) / np.mean(b) - 1):.0f}%; the auction needed {np.mean(calls):.0f} calls on average")
```
```out
grab the nearest:  108.0 m   auction:   94.2 m   best of all 720 ways:   94.2 m
grabbing wastes 15%; the auction needed 33 calls on average
```

The auction finds (nearly) the best plan, only by shouting numbers. For the same job with a boss there is the *Hungarian algorithm*, which is exact.

## Ants leave notes

Ants do not talk about the way to the sugar. They leave a scent on the ground. Many ants on a short path make it smell more, so more ants take it. Leaving messages *in the world* instead of sending them is called **stigmergy**. Robots do it with marks on a shared map: "I was here", "door closed".

::: warn What goes wrong with swarms
- **Radio jam:** a hundred robots that shout at once hear nothing. Talk rarely, talk to few.
- **Old news:** a position from half a second ago is a wrong position. Send the time and the speed with it.
- **One liar:** a single broken robot with a wrong number pulls the whole group along, because consensus trusts everybody. Leave out the largest and the smallest value before you average.
:::

## Where swarms work today

| Work | How |
|---|---|
| Light shows with thousands of drones | in fact **one boss**: every path is planned before the show |
| Warehouses | fleet manager plus local rules |
| Search over the sea or a forest | each drone takes one strip; if one fails, the neighbours share its strip |
| Measuring in fields and lakes | many cheap sensors that move |
| Building like termites | research |

The first line surprises most people. A drone show looks like a swarm, but it is a film.

::: try The human flock
Ten children walk in a yard without talking. Rule: keep the same distance to *two* others that you have secretly chosen. Watch from a window. After a minute, whisper to one child to walk to the gate. What does the group do?
:::

::: nv
In Isaac Lab many agents can share one scene. A `DirectMARLEnv` gives every agent its own observations and rewards (MARL: multi-agent reinforcement learning). Think about who may know what: during training a judge may see everything, while each robot decides only with what it will really see. This is called *centralised training, decentralised execution*.
:::

::: job
**"When would you not use a swarm?"** A good answer has a no in it. Not when one robot can do it, not when a plan must be exact, not when each failure must be explained. Use many when the area is large, the job can be split, and losing one must not matter. Then name the price: radio, charging, repair of many machines, and testing behaviour that nobody wrote down.
:::

::: can
- I can name the three rules of a flock.
- I can explain consensus with the clapping hall.
- I can say why two short cuts make a group agree sooner.
- I can explain an auction and why "take the nearest" is wasteful.
:::

::: quiz
Q: What is emergence?
A: A pattern of the whole group that nobody planned. It comes from simple rules between neighbours.
Q: The second smallest eigenvalue of the graph Laplacian is zero. What does it mean?
A: The group has split into at least two parts that do not hear each other. They can no longer agree.
Q: Why is a drone light show not a real swarm?
A: All paths were planned before by one computer. The drones do not decide from their neighbours.
Q: How do you protect a consensus against one robot that sends nonsense?
A: Throw away the largest and the smallest values of the neighbours before averaging, or use the median.
:::
