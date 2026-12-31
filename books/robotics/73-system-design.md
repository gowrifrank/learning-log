# Drawing a whole robot system
> An empty whiteboard, one sentence from a customer, forty minutes. How experts begin.

::: story The lemonade machine
"Build me a lemonade robot," says the neighbour.

Her brother runs off at once and draws an arm with seven joints.

Tara stays and asks: "How many glasses per hour? Who carries the lemons? What may never happen?"

"Forty glasses. Children are around. No broken glass, ever."

"Then," says Tara, "we need paper cups, a tap that opens by itself, and no arm at all."
:::

## The seven steps

```flow
1 Ask | who, how many, how fast, what may never happen
2 Numbers | turn the wishes into numbers with units
3 Boxes | sense, think, act, and what flows between them
4 Time | give each box a part of the time
5 What breaks | go through each box: it is slow, wrong, dead
6 Prove | how do we test it before a customer sees it
7 Grow | what changes with 10 times, 1,000 times as many
```

Beginners spend 35 of 40 minutes in step 3. Experts spend ten in steps 1 and 2, and ten in 5 and 6. **Say aloud what you leave out**, and why. Leaving out is half of design.

Questions that are almost always worth asking:

| Question | Why it changes the design |
|---|---|
| How many per hour, on the worst day? | average plans break on Monday mornings |
| Who is nearby? Children, trained staff, nobody? | decides speed, sensors, fences |
| What happens if it stands still for an hour? | decides about spare robots and repair |
| What does the job cost today? | decides what the robot may cost |
| What is different in every place? | that is where learning is worth it; the rest may stay simple |
| Is there internet? Always? | decides what must run on the robot |
| Who presses the button when it is stuck? | there is always somebody; plan this person in |

## Design 1: medicine through a hospital

**The sentence:** "Robots shall bring medicine from the pharmacy to twelve wards."

**Ask and count.** 300 trips per day, most between 7 and 11 o'clock: 45 per hour at the peak. 250 m per way. People with crutches, beds, open doors, two lifts. Never: hurt a person, lose a medicine, block an escape way.

```layers
People | app for nurses, helper at a screen for stuck robots
Fleet | orders, which robot goes, lifts, doors, charging
Robot brain | map, own position, path, avoiding people
Safety | certified scanner, brakes, button: works without the brain
Body | drive, battery, locked drawers with a card reader
```

How many robots are needed? Not the average decides but the peak, and waiting times at the lift:

```python
import heapq, random
def day(robots, seed, ride=(1.0, 1.4), per_hour=45, hours=4):
    r = random.Random(seed); t, todo = 0.0, []                    # times in minutes
    while (t := t + r.expovariate(per_hour / 60)) < hours * 60: todo.append((t, "order", t))
    heapq.heapify(todo); free, queue, lifts, trip, wait = robots, [], [0.0, 0.0], [], []
    while todo:
        t, what, order = heapq.heappop(todo)
        if what in ("up", "down"):                                 # stands in front of the two lifts
            k = lifts.index(min(lifts)); go = max(t, lifts[k]); lifts[k] = out = go + r.uniform(*ride); wait.append(go - t)
            if what == "up":
                there = out + r.uniform(3, 5); trip.append(there - order)
                heapq.heappush(todo, (there + r.uniform(1, 4), "down", order))
            else: heapq.heappush(todo, (out + r.uniform(3, 4), "home", order))
            continue
        if what == "order": queue.append(order)
        else: free += 1
        while free and queue:
            free -= 1; heapq.heappush(todo, (t + r.uniform(2, 3), "up", queue.pop(0)))
    return sum(trip) / len(trip), sorted(trip)[int(.95 * len(trip))], sum(wait) / len(wait)
print("robots          usual time   19 of 20 within   waiting per lift ride")
for n, ride, word in ((10, (1.0, 1.4), ""), (12, (1.0, 1.4), ""), (14, (1.0, 1.4), ""), (18, (1.0, 1.4), ""), (40, (1.0, 1.4), ""), (14, (.7, 1.0), "quick lift")):
    a, b, c = (sum(x) / 60 for x in zip(*(day(n, s, ride) for s in range(60))))
    print(f"{n:3d} {word:11s} {a:8.0f} min {b:13.0f} min {c:16.1f} min")
```
```out
robots          usual time   19 of 20 within   waiting per lift ride
 10                   30 min            52 min              0.2 min
 12                   15 min            25 min              0.4 min
 14                   11 min            18 min              0.8 min
 18                   11 min            16 min              1.7 min
 40                   10 min            14 min              2.5 min
 14 quick lift         8 min            12 min              0.2 min
```

With 10 robots the orders pile up. With 14 it works. But then more robots bring almost nothing: **40 robots are hardly better than 14**, they only wait longer in front of the same lift. In the last row nobody bought a robot. Somebody talked to the lift company, and the 14 robots became faster than the 40. The answer to "it is too slow" is often not "more robots".

**What breaks?** Internet away: the robot finishes its trip alone. Lift broken: orders go by hand, the system says so *before* the trip. Robot stuck: after 60 seconds a person sees its camera. Battery old: the fleet watches the charge per trip and sends it to service in time. Drawer opened by the wrong person: impossible without the card, and every opening is written down.

**Prove.** A twin of the building with simulated people, 1,000 mornings. Then one ward at night, one ward by day, then all. Count per 1,000 trips: stops, helper calls, late trips.

## Design 2: the brain of a humanoid

**The sentence:** "A humanoid shall carry out tasks from spoken words in a house."

The heart of this design is **time**. No single brain can think cleverly *and* hold the balance. So several run at different speeds:

| Layer | How often | What it does | If it is late |
|---|---|---|---|
| Understanding | 1 to 2 × per s | "clear the table" → list of steps | the robot waits politely |
| Skill (VLA) | 5 to 30 × per s | pictures → where hands and feet shall go | the last chunk of actions goes on |
| Whole body | 50 to 100 × per s | targets → all joint angles, balance | it falls: **may never be late** |
| Motor | 500 to 2,000 × per s | angle → current | a watchdog switches to soft |

From the light on the camera to the moving hand several stations add up. Each has a normal time and sometimes a bad day:

```python
import numpy as np
rng = np.random.default_rng(0); n = 200_000
parts = {"camera shows, sends": (18, 4), "decode, resize": (6, 2), "network": (45, 9), "whole body": (4, 1), "motor bus": (3, 1)}
times = {k: np.maximum(m * .7, rng.normal(m, s, n)) for k, (m, s) in parts.items()}
hiccup = rng.random(n) < .01; times["network"] = times["network"] + hiccup * rng.exponential(60, n)     # somebody else needs the GPU
total = sum(times.values())
print(f"sum of the normal times {sum(m for m, _ in parts.values())} ms, half of all below {np.median(total):.0f} ms")
for q in (95, 99, 99.9): print(f"  {q:>5}% are below {np.percentile(total, q):4.0f} ms")
for limit in (80, 100, 150):
    late = np.mean(total > limit)
    print(f"limit {limit:3d} ms: late {100 * late:5.2f}% = {late * 10 * 3600:6.0f} times per hour at 10 pictures per second")
```
```out
sum of the normal times 76 ms, half of all below 77 ms
     95% are below   94 ms
     99% are below  104 ms
   99.9% are below  216 ms
limit  80 ms: late 36.79% =  13245 times per hour at 10 pictures per second
limit 100 ms: late  1.66% =    597 times per hour at 10 pictures per second
limit 150 ms: late  0.30% =    107 times per hour at 10 pictures per second
```

Do not design for the median. **Design for the bad moment**: what does the robot do with the one or two pictures of a hundred that come later than 100 ms? Here: the chunk of future actions goes on, and the balance layer does not even notice. That is the reason for the layers.

**What stays on the robot?** Balance, safety, skill. **What may go to a bigger computer?** Understanding, updates, collecting data. Test with this question: *What does the robot do when somebody pulls the plug of the router in mid-step?*

## Design 3: the data factory

**The sentence:** "Our robot is right in 80% of the tries. We need 99%."

This is not a robot question. It is a question of a **circle**, the *data flywheel* from chapter 35:

```flow
Drive | robots work, everything is recorded in a ring
Notice | failure, help from a person, strange pictures
Choose | not all data, only the rare and useful
Repair | show it correctly, multiply it in simulation
Train | new version
Exam | fixed exam + all old failures as a test
Release | first 1% of the robots, then 10%, then all
~ back to: Drive
```

Numbers for the whiteboard: 100 robots × 8 hours × 3 cameras × 5 MB per second (compressed: 0.5) are about 4 TB per day even when compressed. Nobody can look at this. So the *Notice* box is the most valuable one. And one release that is worse than its forerunner must return to the old version **with one click**.

```python
kinds = {"glass in the dark": .08, "cable in the way": .05, "two alike": .04, "strange things": .03}
print("week   works   biggest kind of failure")
for week in range(9):
    worst = max(kinds, key=kinds.get)
    if week % 2 == 0: print(f"{week:4d}  {100 * (1 - sum(kinds.values())):5.1f}%   {worst} ({100 * kinds[worst]:.1f}%)")
    for name in kinds:
        share = (.7 if name == worst else .3 / 3)                 # most of the work goes to the biggest kind
        power = {"strange things": .15}.get(name, .8)            # rare, always different things are hard to learn
        kinds[name] *= 1 - power * share
```
```out
week   works   biggest kind of failure
   0   80.0%   glass in the dark (8.0%)
   2   88.4%   two alike (3.4%)
   4   92.8%   strange things (2.8%)
   6   94.0%   strange things (2.3%)
   8   95.0%   strange things (1.8%)
```

The first weeks are a joy: the big kinds melt. Then "strange things" is on top and shrinks very slowly, because it is always something new. That is the famous **long tail**. From 80 to 95 one needs data; from 95 to 99 one needs *better rules for what to do when one does not know*: ask, stop, put it aside.

::: warn The three sentences that make experts nervous
"We will use AI for that." (Which input, which output, how good, how fast?) · "That never happens." (How often per million trips?) · "We test it at the customer's." (Then the customer is your test robot.)
:::

::: try Forty minutes, one sheet
Set a timer. Design *one* of these on paper with the seven steps: a robot that waters plants in a greenhouse · drones that check 40 km of power lines · a dog robot that walks through a factory at night and listens · an arm that loads a dishwasher. In the end count: do you have at least five numbers with units, and three failures with an answer?
:::

::: nv One possible tool map for such a design
*Twin of the building and simulated people:* Omniverse, Isaac Sim. *Position, 3D seeing, path:* Isaac ROS with cuVSLAM, nvblox, cuMotion. *Skill:* GR00T, trained with Isaac Lab and data from Cosmos. *Computer on board:* Jetson. *Data circle:* OSMO. *Safety thinking:* Halos. A good design also says where a simple part is enough, and names a rival for each big choice.
:::

::: job
**"Design a system for ..."** The first two minutes decide. Do not draw. Ask three questions, write four numbers, and say: "I will first make the simple version that works, then look at what breaks, then at a thousand of them. Is that good for you?" Then you are leading the conversation.
:::

::: can
- I can go through the seven steps in forty minutes.
- I can turn a wish into numbers with units.
- I can split time between layers and design for the bad moment.
- I can say for each box what happens if it is slow, wrong or dead.
- I can explain the data circle and the long tail.
:::

::: quiz
Q: The robots are too slow at the peak. More robots do not help. What do you suspect?
A: A shared bottleneck such as a lift, a door or a charging place. Find it before you buy anything.
Q: Why does the balance run in its own layer with its own time?
A: It may never be late. The clever layers sometimes need longer, and then the robot must still stand.
Q: A new policy is better on average but fails at two old failures. Release?
A: Not to all. Old failures belong to the exam. Look at them, repair, or release to a few robots with a way back.
Q: What is the first sentence that you say about "carry medicine through a hospital"?
A: A question: how many trips at the busiest hour, who is in the corridor, and what may never happen?
:::
