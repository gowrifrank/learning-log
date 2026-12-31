# Which robot should you build?
> From five euros to five thousand, and the small sums that save you from buying the wrong motor.

::: story The wish list
Tara has read about every robot in this book. Now she has a list: a humanoid, a dog, a drone, a spider and a submarine.

"Good list," says grandfather. "Which one first?"

"The humanoid!"

"How many motors?"

"Twenty-five."

"And how many motors have you repaired so far?"

Tara looks at Bolt, who has two. She crosses out nothing. But she writes numbers in front of the names.
:::

## The ladder

Each step teaches one new big thing. Whoever jumps learns three at once and does not know which of them is broken.

| Step | Robot | Motors | You learn | Money (very roughly) |
|---|---|---|---|---|
| 0 | **Only simulation** | as many as you like | everything except dirt | 0 |
| 1 | Shoebox car | 2 | motors, sensors, loops | 30 to 80 € |
| 2 | Car with camera and small computer | 2 to 4 | ROS 2, maps, seeing | 150 to 400 € |
| 3 | Small arm (SO-101) with a second one to teach | 6 + 6 | arms, imitation learning | 200 to 500 € |
| 4 | Spider with six legs | 18 | gaits, many joints | 150 to 500 € |
| 5 | Small drone, bought kit | 4 | fast control, safety, law | 200 to 600 € |
| 6 | Robot dog, open design or bought | 12 | balance, reinforcement learning | 500 to several thousand € |
| 7 | Small humanoid | 16 to 30 | everything together | a few thousand € and patience |

Prices are different in each country and each year. The order is more important than the numbers.

**Step 0 is not a consolation prize.** With a free simulator you can make a dog walk this week. Many people who work on robots every day touch a real one only once a month.

::: tip Why the small arm is such a good second robot
The SO-101 is an open design by The Robot Studio and Hugging Face. You move a *leader* arm with your hand, a *follower* arm copies it, and the [LeRobot](https://github.com/huggingface/lerobot) software records, trains and runs a policy. In one weekend you touch hardware, data, learning and testing. NVIDIA has a [free course](https://docs.nvidia.com/learning/physical-ai/) that takes the same arm from simulation to reality.
:::

## Sum 1: is the motor strong enough?

The most common mistake: everything is printed, screwed and wired, and the leg does not lift the body. A two-minute sum saves you two weeks.

```formula
turning force = weight × distance from the axle
```

*Read it aloud:* a kilogram on a long arm is heavier than a kilogram on a short one. Sellers write **kg·cm**: 20 kg·cm holds 20 kg at 1 cm, or 1 kg at 20 cm. And never use more than about a third of the printed number, because it is the value at which the motor *stands still and gets hot*.

```python
def leg_check(name, body_kg, legs_down, reach_cm, motor_kgcm, share=1/3):
    need = body_kg / legs_down * reach_cm                        # each leg on the ground carries its part
    allowed = motor_kgcm * share
    word = "fine" if need <= allowed * .8 else "just so" if need <= allowed else "TOO WEAK"
    print(f"{name:34s} needs {need:5.1f} kg·cm, may use {allowed:4.1f} of {motor_kgcm:3.0f}: {word}")
leg_check("spider 1.2 kg, 3 legs down, 6 cm", 1.2, 3, 6, 9)
leg_check("same with better motors",          1.2, 3, 6, 20)
leg_check("spider 2.5 kg with big battery",   2.5, 3, 6, 20)
leg_check("dog 2.5 kg, 2 legs down, 10 cm",   2.5, 2, 10, 35)
def arm_check(parts, load_kg, motor_kgcm):                       # parts: (weight in kg, distance in cm) from the shoulder
    need = sum(w * d for w, d in parts) + load_kg * max(d for _, d in parts)
    return need, motor_kgcm / 3
for load in (0, .1, .3):
    need, may = arm_check([(.08, 6), (.09, 13), (.07, 22), (.06, 28)], load, 30)
    print(f"arm of 28 cm with {load * 1000:3.0f} g in the hand: shoulder needs {need:4.1f}, may use {may:.0f} kg·cm")
```
```out
spider 1.2 kg, 3 legs down, 6 cm   needs   2.4 kg·cm, may use  3.0 of   9: fine
same with better motors            needs   2.4 kg·cm, may use  6.7 of  20: fine
spider 2.5 kg with big battery     needs   5.0 kg·cm, may use  6.7 of  20: fine
dog 2.5 kg, 2 legs down, 10 cm     needs  12.5 kg·cm, may use 11.7 of  35: TOO WEAK
arm of 28 cm with   0 g in the hand: shoulder needs  4.9, may use 10 kg·cm
arm of 28 cm with 100 g in the hand: shoulder needs  7.7, may use 10 kg·cm
arm of 28 cm with 300 g in the hand: shoulder needs 13.3, may use 10 kg·cm
```

Two ways out when it is too weak: a stronger motor (heavier, so calculate again!) or a **shorter leg**. The second costs nothing.

## Sum 2: how long does it run?

```python
def minutes(cells, amp_hours, watts, usable=.8):
    wh = cells * 3.7 * amp_hours                                 # a lithium cell has about 3.7 volts
    return wh, 60 * wh * usable / watts
for name, cells, ah, parts in (
    ("shoebox car",       2, 2.2, {"2 motors": 4, "small board": 1}),
    ("car with camera",   3, 5.0, {"motors": 12, "computer": 15, "camera, laser": 6}),
    ("spider, 18 servos", 2, 5.0, {"servos, walking": 45, "board": 3}),
    ("small drone",       4, 1.5, {"4 motors, hovering": 160, "electronics": 6})):
    w = sum(parts.values()); wh, m = minutes(cells, ah, w)
    print(f"{name:18s} {wh:5.1f} Wh, {w:3d} W: about {m:4.0f} minutes")
```
```out
shoebox car         16.3 Wh,   5 W: about  156 minutes
car with camera     55.5 Wh,  33 W: about   81 minutes
spider, 18 servos   37.0 Wh,  48 W: about   37 minutes
small drone         22.2 Wh, 166 W: about    6 minutes
```

A second trap: motors that start all together pull much more than their average for a moment. The voltage drops, the computer restarts, and you look for a mistake in your program for three days. **Give motors and computer separate supplies** and join only the minus wires.

## A shopping list that is never wrong

- a multimeter (the most useful 15 € in this book)
- a power supply with a current limit
- spare motors: if you need 6, buy 8
- connectors that fit only one way round
- a big red switch
- a box with a lid, to keep it all together

::: warn Three things that can really hurt you
**Lithium batteries** burn when they are pierced, squeezed or charged wrongly. Charge them only with the right charger, never alone in the house at night, on a stone floor. **Propellers** cut. Take them off for every test on the table. **Mains voltage** (the socket in the wall) can kill; buy finished power supplies and never open them.
:::

## The plan that gets finished

Most hobby robots die in a drawer at 70%. These five habits save them:

1. **One sentence** that says what it must do: "It walks two metres over my carpet."
2. **Something moves in the first weekend**, even if it is ugly.
3. **A video each Sunday**, also of failures. After two months you have a story to show.
4. **The next small step** is written on a piece of paper *before* you stop for the day.
5. **Simulation twin first**: if it does not walk there, it won't walk here.

And publish it: photos, parts list, code, *and what went wrong*. The last part is what other builders thank you for.

::: nv
A nice modern path: draw or download the robot → URDF → import to Isaac Sim (chapter 39) → train in Isaac Lab (chapter 43) → export the policy (chapter 46) → run it on a Jetson or a small board on the real robot. Without a strong graphics card, use a rented cloud computer for the training hours only and do the rest on your own.
:::

::: job
**"Show me something you have built."** One finished small robot beats five begun big ones. Tell it in two minutes: the one sentence, a video, the hardest problem, *how you found out what was wrong*, one number ("8 of 10 tries"), and what you would do differently. Have the failures ready. Experienced people ask for them first.
:::

::: can
- I can choose my next robot from the ladder and say what it teaches me.
- I can calculate if a servo is strong enough.
- I can estimate how long a battery lasts.
- I can name the three really dangerous things.
:::

::: quiz
Q: A servo is sold with 15 kg·cm. How much should you plan with?
A: About a third: 5 kg·cm. The printed value is the one at which it stands still and overheats.
Q: The leg is too weak. What costs nothing?
A: Make the leg shorter. Half the distance needs half the turning force.
Q: The computer restarts whenever the motors start. What is the likely reason?
A: The motors pull so much current that the voltage drops. Use separate supplies and connect the minus wires.
Q: Why is simulation step 0 and not a consolation?
A: It is free, nothing breaks, and you learn gaits, control and training at once. The same policy can later move to a real robot.
:::
