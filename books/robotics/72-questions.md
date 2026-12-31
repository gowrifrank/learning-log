# Sixty questions and good answers
> Cover the answers with a sheet of paper. Say yours out loud. Then look.

::: story The examiner in the mirror
Each evening Tara asks herself one question in the bathroom mirror, with toothpaste in her mouth. "Why doesh a robot fall?" On the first evening she needs four minutes. On the tenth she needs forty seconds, and her little brother understands it.

"You did not become cleverer," says grandmother. "You became *clearer*."
:::

## How to use this chapter

An answer has three steps: **one sentence** that a child understands, **one step deeper**, and **one example with a number**. Stop after that. Whoever talks for five minutes was not asked for five minutes.

Mark each question: green (said it well), yellow (nearly), red (no idea). Tomorrow only yellow and red. The number in brackets is the chapter.

## Movement and maths

::: quiz
Q: 1. What is the difference between forward and inverse kinematics? (11, 12)
A: Forward: joint angles are known, where is the hand? Always one answer. Inverse: the place of the hand is known, which angles? None, one, many or endlessly many answers.
Q: 2. What is a frame, and what is the most common mistake with it? (8)
A: A point of view with origin and directions. Most mistakes come from a wrong order of transforms or a mixed-up direction ("camera in world" against "world in camera").
Q: 3. Why use quaternions when three angles are enough? (7)
A: Three angles have places where two axes fall together (gimbal lock) and they mix badly. Quaternions have four numbers and no such place. Remember that q and −q are the same rotation.
Q: 4. What does the Jacobian tell you? (13)
A: How fast the hand moves for each joint speed. Its transpose turns forces at the hand into joint torques. Near a singularity one direction of the hand is lost.
Q: 5. What happens at a singularity and what do you do? (13)
A: Small hand movements demand huge joint speeds. Plan around it, or use damped least squares, which accepts a small error for calm joints.
Q: 6. What does a seventh joint bring to an arm? (12)
A: The same hand pose with many elbow positions: room to avoid obstacles, joint limits and singularities.
Q: 7. Explain P, I and D without a formula. (15)
A: P pulls towards the goal, D brakes when it comes too fast, I removes the small error that stays, for example because of gravity. Too much I swings.
Q: 8. What is integral windup? (15)
A: The motor is already at its limit but I keeps on adding. Later it overshoots strongly. Stop adding while the motor is at its limit.
Q: 9. When do you use impedance control instead of position control? (16)
A: When something is touched. Position control pushes against a wall with all its power; impedance control behaves like a spring with a chosen stiffness.
Q: 10. What does MPC do that PID cannot? (16)
A: It looks ahead with a model, respects limits and chooses the best plan again in each step. The price is computing time and the need for a model.
Q: 11. RRT or trajectory optimisation? (18)
A: RRT finds *some* way through difficult rooms but it is jagged. Optimisation makes smooth, short ways but can get stuck. Often one finds, the other polishes.
Q: 12. What makes a trajectory "smooth"? (17)
A: Speed and acceleration do not jump and the jerk stays limited. This protects gears and cargo and lets the controller follow.
:::

## Legs, wings and strange bodies

::: quiz
Q: 13. When does a standing robot fall? (21, 53)
A: Standing still: when its centre of mass leaves the area between its feet. Moving: when the capture point is so far out that no step can reach it.
Q: 14. ZMP, capture point: what is the difference? (53)
A: The ZMP is the place under the foot where the ground pushes back; it must stay inside the foot. The capture point says where to step so that you come to rest.
Q: 15. Why do almost all walking policies use a PD controller below the network? (43, 55)
A: The network gives target angles 50 times per second, the PD loop follows them hundreds of times per second. This is stable, soft on contact and easy to transfer to reality.
Q: 16. What is a teacher-student policy? (34, 55)
A: The teacher knows secrets of the simulation such as friction and ground height. The student sees only real sensors and their history and learns to imitate the teacher.
Q: 17. Why do six legs make life easier than two? (56)
A: Three feet can always stand on the ground as a triangle. The robot may stop at any moment without falling.
Q: 18. A drone has four motors but can move in six ways. How does it get sideways? (58)
A: It is under-actuated. It must tilt first; then a part of its thrust points sideways.
Q: 19. Why does a drone need an inner and an outer loop? (58)
A: Turning is fast, moving is slow. The inner loop holds the angle very quickly, the outer one tells it which angle is needed for the place.
Q: 20. Why does a robot boat or a diving robot need a model of drift? (62)
A: The water itself moves. Without a measurement of the current the robot believes it is moving where it is only pointing.
Q: 21. What does "cost of transport" compare? (52, 57)
A: Energy per weight and distance. Wheels are far better on flat ground; legs win only where wheels cannot go.
:::

## Seeing and knowing

::: quiz
Q: 22. What do the camera's inner and outer parameters mean? (22)
A: Inner: focal length, image centre, lens distortion. Outer: where the camera is and where it looks.
Q: 23. Why does depth from two cameras get worse far away? (22)
A: The difference between the pictures shrinks with 1/distance; one pixel of error makes a depth error that grows with distance squared.
Q: 24. Explain a Kalman filter to a child. (24)
A: Guess where the ball is now, look, and then believe a mixture. Trust the eye more in good light and the guess more in fog.
Q: 25. When is a Kalman filter the wrong tool? (24)
A: When there are several possible places at once, or strange outliers. Then use a particle filter, a factor graph or a robust check before the filter.
Q: 26. What is loop closure in SLAM and why is it dangerous? (25)
A: Recognising a place that one has already visited, which corrects the drift of the whole map. A *wrong* recognition folds the whole map.
Q: 27. mAP is 0.9. Will the robot grasp well? (23, 35)
A: Unknown. The score counts frames around objects. The robot needs the exact position, on time, for *its* objects. Measure the success of grasping.
Q: 28. Your sensor data are 80 ms old. What do you do? (24, 28)
A: Give each measurement a time stamp, use the state of the robot at *that* time, and predict to now. First of all measure the delay.
Q: 29. How do you join a fast unsure sensor and a slow sure one? (24)
A: The fast one (IMU) carries the estimate, the slow one (camera, GPS) corrects its drift.
:::

## Learning

::: quiz
Q: 30. What is overfitting, and how do you see it? (29)
A: The model has learned the examples by heart. Training error falls, the error on unseen examples rises.
Q: 31. Reinforcement or imitation learning? (31, 32)
A: Trying is good when a simulator is fast and success is easy to score (walking). Copying is good when a person can show it but nobody can write the reward (folding).
Q: 32. Why does a policy that was cloned drift away? (32)
A: Small errors bring it to situations that no demonstration shows, and there it makes larger ones. Remedies: show corrections, predict chunks of actions, add noise to the demonstrations.
Q: 33. Why PPO for walking robots? (31)
A: It is stable, simple and uses thousands of parallel simulations well. It wastes samples, but they cost almost nothing on a GPU.
Q: 34. The reward rises but the robot does nonsense. Why? (31)
A: It has found a gap in the reward. Watch films, look at each part of the reward alone, and measure success separately.
Q: 35. What does domain randomisation do and when does it hurt? (34)
A: It changes friction, masses, delays and light so that reality is just one more variant. Too much makes the policy timid or impossible to train.
Q: 36. Name the three biggest gaps between simulation and reality. (34)
A: Contact and friction, motors with delay and play, and camera pictures. Measure your real robot before you randomise blindly.
Q: 37. What is a VLA model? (33, 47)
A: A network that takes pictures and a sentence and gives robot actions. The language and vision part is pre-trained; the action part learns from robot data.
Q: 38. Why do modern policies use diffusion or flow matching for actions? (33)
A: One can pass left or right of a tree. The average goes into the tree. These methods choose *one* good way instead of the average.
Q: 39. Why predict a chunk of 16 actions and not one? (32, 47)
A: It is calmer, hides slow computing time and follows a plan. The price: it reacts later, so chunks are overlapped or shortened.
Q: 40. What is a world model good for? (48)
A: It continues the world in the head: for making data, for testing policies and for planning. It can also dream wrong physics, so check against reality.
Q: 41. 45 of 50 against 41 of 50: is A better? (35)
A: Not shown. The ranges overlap widely. Use the same start positions for both and many more trials.
:::

## Simulation and the NVIDIA tools

::: quiz
Q: 42. What is OpenUSD, and what is a layer? (38)
A: A language for describing scenes that many programs share. Layers lie on top of each other; the stronger one overrides without destroying the weaker one.
Q: 43. Isaac Sim or Isaac Lab? (40, 43)
A: Isaac Sim is the simulator with sensors, pictures and robots. Isaac Lab is the framework for learning on top of it, with thousands of environments at once.
Q: 44. Why does a simulated stack of boxes tremble? (42)
A: Time step too large, too few solver steps, bad mass ratios or shapes that overlap. Smaller steps first, then more iterations.
Q: 45. Why must collision shapes be simple? (42)
A: Contact between convex shapes is fast and stable. A detailed triangle mesh is slow and makes jumping contacts. Use a few convex parts.
Q: 46. What is PhysX, what is Newton, what is Warp? (37, 42)
A: PhysX: the long-proven engine in Isaac Sim. Newton: an open engine for robotics, built on Warp. Warp: Python functions that run on the GPU and can be differentiated.
Q: 47. Your training on the GPU is slow and the card is only half busy. Where do you look? (37)
A: Copies between CPU and GPU, a loop in Python over environments, waiting for data. Measure with a profiler first.
Q: 48. What makes an asset "SimReady"? (50)
A: Not only the look: true size, mass, friction, collision shape, labels and standard structure, so that it works without repair.
Q: 49. How do you get a network from the training computer onto a Jetson? (46)
A: Export (for example ONNX), optimise (TensorRT, perhaps INT8), measure time *and* success again on the device, watch heat and power mode.
Q: 50. What costs success when you go to INT8? (46)
A: A bad calibration. Use typical real data for it, keep sensitive layers in higher precision and repeat the full exam.
:::

## Software, tests and safety

::: quiz
Q: 51. Topic, service or action in ROS 2? (27)
A: Topic: a stream such as camera pictures. Service: a short question with an answer. Action: a long task with progress that can be cancelled.
Q: 52. Messages do not arrive although both nodes run. What do you check? (27)
A: The QoS settings (reliable against best effort), the domain number, the topic name, the message type and the network.
Q: 53. What does "real time" mean? (28)
A: Not "fast" but "never late". A loop of 10 ms that sometimes needs 30 ms is worse than one that always needs 15.
Q: 54. The robot fails once in 200 runs. How do you find the fault? (28)
A: Record everything always, repeat the recording in simulation, compare the bad run with a good one and find the *first* moment where they part. Change one thing at a time.
Q: 55. What must happen when the camera cable breaks? (28, 51)
A: A watchdog notices that data are missing, the robot goes to a safe state by itself, and it reports the reason.
Q: 56. How do you use a neural network in a robot that works next to people? (51)
A: The network proposes, a small tested safety layer decides: limits for speed, force and distance on certified sensors that do not depend on the network.
:::

## Estimates and people

::: quiz
Q: 57. How many pictures does a camera robot make in a day? (guess with sums)
A: 30 per second × 3,600 × 8 hours is about 860,000. At 1 MB each that is nearly 1 TB. So one does not store everything but only the interesting moments.
Q: 58. How long would it take to get 100,000 demonstrations of 30 seconds?
A: 3 million seconds are about 830 hours of pure showing. With pauses and failures perhaps twice as much: ten people for two to three weeks.
Q: 59. Tell me about a mistake that you made.
A: A true one. What happened, how you noticed, what you did, what you *changed* so that it cannot happen again. No mistake that is secretly a compliment.
Q: 60. A colleague wants to ship and you are not sure that it is safe. What do you do?
A: Name the exact danger and what evidence is missing, propose the smallest test that brings it, and bring in the person who is responsible for safety. Do not stay silent, do not only say no.
:::

## A coach that knows your weak spots

```python
import random
random.seed(4)
topics = {"movement": 12, "bodies": 9, "seeing": 8, "learning": 12, "simulation": 9, "software": 6, "people": 4}
skill = {"movement": .7, "bodies": .5, "seeing": .4, "learning": .6, "simulation": .8, "software": .3, "people": .6}  # hidden truth
def ask(topic): return random.random() < skill[topic]
def train(choose, days=30, per_day=8):
    global skill
    keep = dict(skill); seen = {t: [1, 2] for t in topics}         # right answers, questions (one of two to begin with)
    for _ in range(days * per_day):
        t = choose(seen); ok = ask(t); seen[t][0] += ok; seen[t][1] += 1
        skill[t] += .02 * (1 - skill[t]) * (1.0 if ok else 1.6)     # one learns more from a miss, if one looks at the answer
    ready = sum(skill[t] * n for t, n in topics.items()) / 60, min(skill.values())
    skill = keep; return ready
favourite = lambda seen: random.choices(list(topics), [skill[t]**3 for t in topics])[0]
weakest = lambda seen: random.choices(list(topics), [(1 - r / n)**2 + .02 for r, n in seen.values()])[0]
for name, how in (("what I like", favourite), ("mostly what I miss", weakest)):
    runs = [train(how) for _ in range(200)]
    print(f"{name:19s} knows {100 * sum(a for a, _ in runs) / 200:3.0f}% of the 60, weakest topic {100 * sum(b for _, b in runs) / 200:3.0f}%")
```
```out
what I like         knows  76% of the 60, weakest topic  36%
mostly what I miss  knows  81% of the 60, weakest topic  73%
```

The same time, the same number of questions. Only the *choice* is different. The whole gets a little better, and the big hole is gone: the weakest topic stands at 73% and not at 36%. The learning rule in this toy is my assumption, but the pattern is well known from real learners: practising what you already know feels nice and brings little.

::: try Ten evenings, six questions
Each evening six questions, out loud, standing. Record yourself with your phone on the first and on the last evening. Hear both. (Everybody hates their own voice. Do it anyway.)
:::

::: job
**When you do not know the answer** say: "I don't know that. I would find out like this ..." and then think aloud. This is not a trick. On most days, nobody in the room knows the answer. They want to see how you walk when there is no path.
:::

::: can
- I can answer each question in one sentence, one step deeper, and with one number.
- I have marked all sixty in green, yellow and red.
- I practise the red ones first.
- I can say "I don't know" and go on thinking aloud.
:::
