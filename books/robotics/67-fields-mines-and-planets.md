# Out in the mud: farms, building sites, rescue, other planets
> No flat floor, no Wi-Fi, no help. Welcome outside.

::: story Bolt in the garden
Bolt has driven all winter on the kitchen floor. Today is the first day of spring, and Tara puts it on the grass.

Bolt drives ten centimetres. A stalk winds around its axle. The sun shines into its eye. A wheel sinks into the soft earth and turns, turns, turns. The display says proudly: *moved 2.0 m*.

"It thinks it has arrived," says Tara.

"It has arrived," says grandfather. "In real life."
:::

## What is different outside

| Inside | Outside |
|---|---|
| flat floor | mud, stones, slopes, holes under the grass |
| lamps | low sun, shadows, fog, night |
| walls to measure | an empty field looks the same everywhere |
| Wi-Fi | nothing, for hours |
| a socket | carry your energy or collect it |
| 20 °C | −20 to +50 °C, rain, dust |
| a technician next door | the next workshop is two hours away, or 200 million kilometres |

People in this branch have a saying: **the three D's**. Robots go where work is *dull, dirty and dangerous*.

## The farm

**Tractors that steer themselves** are the most common outdoor robots on Earth. They follow satellite positions. Normal satellite navigation is wrong by a few metres. With a second receiver that stands still nearby and says "right now everything is wrong by so much", it becomes **two centimetres**. This is called **RTK**.

**Weeding robots** are a lovely problem for a beginner's mind: a camera sees every plant, a network says *carrot* or *weed*, and a knife, a hot laser or a tiny drop hits only the weed. If only the weed is sprayed, much less poison is needed.

**Picking fruit** is still hard. A strawberry hides behind a leaf, is soft, and must be cut and not pulled. And it must cost only a few cents.

## The building site

A building site is a factory that looks different every morning. So the robots that succeed do *one* narrow thing: draw the plan on the floor, drill holes in the ceiling, tie steel, scan every evening and compare with the 3D plan ("this wall is 4 cm too far left"). The comparison needs good digital twins (chapter 50).

## The mine

In open mines, trucks as big as houses drive without drivers. It works earlier there than on roads. Why? A private road, no children, no bicycles, every other car is known. **Choosing the right place is half of the solution.** Remember this trick when somebody asks you to automate something: *can we make the world simpler instead of the robot cleverer?*

## The wheel that lies

A wheel that turns is no proof that the robot moves. On sand it **slips**.

```formula
slip = 1 − (real speed ÷ speed of the wheel)
```

0 means perfect grip; 1 means that you are digging your own grave. Here a rover drives up a dune. It compares wheels and camera (which looks at the stones on the ground) and decides:

```python
import numpy as np
def climb(slope_deg, careful, seconds=60, dt=.5, seed=4):
    rng, x, sink, used = np.random.default_rng(seed), 0.0, 0.0, 0.0
    for k in range(int(seconds / dt)):
        wheel = .10                                              # m/s, what the wheels say
        slip = np.clip((slope_deg / 28)**2 + 6 * sink + rng.normal(0, .02), 0, 1)
        real = wheel * (1 - slip)
        x += real * dt; used += wheel * dt
        sink = min(.25, sink + .025 * max(0, slip - .45) * dt)   # above 45% slip the wheels dig, down to the axle
        seen = np.clip(1 - (real + rng.normal(0, .003)) / wheel, 0, 1)
        if careful and k > 6 and seen > .6: return x, used, sink, f"stopped after {k * dt:.0f} s, goes back"
    return x, used, sink, "went on to the end"
for slope in (5, 15, 20, 24):
    for careful in (False, True):
        x, used, sink, end = climb(slope, careful)
        print(f"{slope:2d}° {'careful' if careful else 'blind  '}  wheels say {used:3.1f} m, really {x:4.1f} m, sunk {100 * sink:4.1f} cm: {end}")
```
```out
 5° blind    wheels say 6.0 m, really  5.8 m, sunk  0.0 cm: went on to the end
 5° careful  wheels say 6.0 m, really  5.8 m, sunk  0.0 cm: went on to the end
15° blind    wheels say 6.0 m, really  4.3 m, sunk  0.0 cm: went on to the end
15° careful  wheels say 6.0 m, really  4.3 m, sunk  0.0 cm: went on to the end
20° blind    wheels say 6.0 m, really  0.5 m, sunk 25.0 cm: went on to the end
20° careful  wheels say 0.7 m, really  0.3 m, sunk  1.4 cm: stopped after 6 s, goes back
24° blind    wheels say 6.0 m, really  0.1 m, sunk 25.0 cm: went on to the end
24° careful  wheels say 0.4 m, really  0.1 m, sunk  3.6 cm: stopped after 4 s, goes back
```

The careful rover does not reach the top. But tomorrow it can still drive. The Mars rover *Spirit* got stuck in soft sand in 2009 and never came free.

## Rescue

After an earthquake each hour counts. Snake robots look into gaps, drones make a map, dogs with four robot legs climb the rubble. Three lessons that rescue teams repeat:

1. **The radio ends behind the second wall.** The robot must come back by itself or drop small radio boxes like bread crumbs.
2. **People are tired.** An operator with gloves, in the rain, after 20 hours. Three big buttons beat thirty small ones.
3. **Do not become a second accident.** A robot that blocks the only tunnel is worse than none.

## Another planet

A radio signal flies at the speed of light, 300,000 km per second. That sounds fast.

```python
places = {"space station": 400e3, "Moon": 384.4e6, "Mars, near": 54.6e9, "Mars, far": 401e9, "Jupiter, near": 588e9}
for name, metres in places.items():
    there_back = 2 * metres / 299_792_458
    text = f"{there_back:.4f} s" if there_back < .1 else f"{there_back:.1f} s" if there_back < 90 else f"{there_back / 60:.0f} min"
    print(f"{name:15s} question and answer: {text:>10s}   a rover at 4 cm/s drives {there_back * .04:7.1f} m in that time")
```
```out
space station   question and answer:   0.0027 s   a rover at 4 cm/s drives     0.0 m in that time
Moon            question and answer:      2.6 s   a rover at 4 cm/s drives     0.1 m in that time
Mars, near      question and answer:      6 min   a rover at 4 cm/s drives    14.6 m in that time
Mars, far       question and answer:     45 min   a rover at 4 cm/s drives   107.0 m in that time
Jupiter, near   question and answer:     65 min   a rover at 4 cm/s drives   156.9 m in that time
```

You cannot steer a Mars rover with a joystick. When you see the cliff, you have been over it for minutes. So people send a plan for the *day*, and the robot drives by itself, looks for stones and stops when it is unsure. When a helicopter named *Ingenuity* flew on Mars in 2021, each flight was over before anybody on Earth knew that it had begun.

Then the energy. A rover with solar panels must keep house:

```python
def nights_survived(panel_m2, dust_per_day, clean_every=None, battery=900.0, heat=420.0, drive=250.0, days=400):
    """Wh. Each day: collect sun. Each night: heaters must run, or the electronics freeze and die."""
    charge, clear, driven = battery, 1.0, 0
    for day in range(1, days + 1):
        clear *= 1 - dust_per_day                                # dust settles on the panel
        if clean_every and day % clean_every == 0: clear = min(1.0, clear + .5)   # a lucky gust of wind
        charge = min(battery, charge + panel_m2 * 590 * .25 * 5 * clear)          # sun x efficiency x good hours
        if charge > heat + drive + 100: charge -= drive; driven += 1
        charge -= heat
        if charge <= 0: return day, driven
    return days, driven
for text, args in (("1.0 m² panel, dusty", (1.0, .004)), ("1.5 m² panel, dusty", (1.5, .004)), ("1.0 m², wind cleans every 90 days", (1.0, .004, 90))):
    alive, driven = nights_survived(*args)
    print(f"{text:36s} alive for {alive:3d}{'+' if alive == 400 else ' '} days, drove on {driven} of them")
```
```out
1.0 m² panel, dusty                  alive for 157  days, drove on 76 of them
1.5 m² panel, dusty                  alive for 262  days, drove on 177 of them
1.0 m², wind cleans every 90 days    alive for 400+ days, drove on 310 of them
```

This little model has the same ending as real missions: solar robots on Mars died of **dust and cold**, not of broken legs. That is why the newer large rovers carry a small nuclear battery.

And there is **no repair**. So everything important exists twice, every program has a *safe mode* ("stop, turn the antenna to Earth, wait"), and the slow, old, radiation-proof computer wins against the fast new one.

::: warn The field eats demos
A robot that works on a sunny Tuesday has been tested once. Write down: rain, mud on the lens, low sun, a dog, a gate left open, no satellites under trees, 5% battery at the far end. Go through the list on purpose. It is called an **operational design domain**: the honest description of where the robot may work and where not.
:::

::: nv
Outside work needs pictures of rain, dust and night that nobody has filmed. This is where synthetic data (chapter 41) and world models (chapter 48) are used: one real recording becomes twenty kinds of weather. Isaac Lab has rough-ground tasks for four-legged robots (chapter 54), and the ground can be made softer and more slippery at random.
:::

::: try Feel the slip
Mark one tooth of a toy car's wheel. Count ten turns on a table and measure the way. Now ten turns in dry sand, then on a small sand hill. Calculate the slip each time. At which slope does the car dig?
:::

::: job
**"Our robot works in the hall. Now the customer wants it in the yard."** Do not say yes or no at once. Ask about ground, slope, rain, light, people, radio and how far help is. Then list what changes: tyres, protection against water and dust (the *IP number*, IP67 for example), a sensor that sees the ground itself, a slip check, a way to come home without radio. Offer a first step: dry days, daylight, a fenced part of the yard.
:::

::: can
- I can name five differences between inside and outside.
- I can explain RTK in one sentence.
- I can calculate slip and say why the wheel lies.
- I can explain why Mars rovers must decide for themselves.
:::

::: quiz
Q: The wheels turned 10 metres, the camera says 4 metres. How large is the slip?
A: 1 − 4 ÷ 10 = 0.6, so 60%. Stop and choose another way.
Q: Why did trucks without drivers succeed in mines before they did in cities?
A: The place is simpler: private roads, known vehicles, hardly any people on foot.
Q: What do solar robots on Mars usually die of?
A: Dust on the panels and then the cold nights, when the battery can no longer feed the heaters.
Q: What is an operational design domain?
A: The honest list of conditions under which the robot may work: ground, weather, light, speed, people.
:::
