# Who does what?
> Twelve jobs around one robot, and how the same job changes from beginner to senior.

::: story The orchestra
Tara visits a robot workshop. She expects one genius with wild hair. She finds twenty people.

One listens to a motor with a stethoscope. One draws a gripper. One watches four thousand dogs fall over on a screen. One makes a kitchen that exists only in the computer. One asks everybody the same annoying question: "And what if it breaks?"

"Which one is the robot builder?" asks Tara.

"All of us," says the one with the stethoscope. "It is an orchestra. Nobody plays a whole symphony alone."
:::

## Twelve chairs in the orchestra

| Job | In one sentence | Typical tools | Chapters |
|---|---|---|---|
| **Robotics software engineer** | makes all the parts talk to each other, on time | C++, Python, ROS 2, Linux | 26 to 28, 45 |
| **Motion & control engineer** | makes movements exact, smooth and stable | C++, maths, MuJoCo, Drake, cuRobo | 11 to 18, 44 |
| **Perception engineer** | turns pictures and laser points into things and places | PyTorch, OpenCV, CUDA | 22 to 25 |
| **Robot learning engineer** | lets robots learn by trying and by copying | PyTorch, Isaac Lab, LeRobot | 29 to 35, 43, 47 |
| **Simulation engineer** | builds the world in which everything is tested | Isaac Sim, PhysX, Newton, OpenUSD, Python | 38 to 43 |
| **Technical artist, SimReady** | makes 3D things that look right *and* behave right | Blender, Omniverse, OpenUSD | 38, 41, 50 |
| **Embedded engineer** | writes the program that sits next to the motor | C, C++, microcontrollers, CAN bus | 3, 26, 46 |
| **Systems & performance engineer** | makes it ten times faster | CUDA, C++, Warp, profilers, TensorRT | 37, 46 |
| **Test & safety engineer** | finds the fault before the customer does | test automation, statistics, standards | 28, 35, 51 |
| **Infrastructure engineer** | keeps data, computers and nightly tests running | Docker, cloud, OSMO, databases | 49 |
| **Solutions architect, field engineer** | stands between the customer's problem and the technology | everything a bit, talking a lot | 50, 73 |
| **Research scientist** | answers questions that nobody has answered yet | papers, maths, PyTorch, patience | 74 |

Few people sit on one chair only. The strongest profile looks like a **T**: one thing really deep (the stem), and enough of all others to understand them (the bar).

::: key Bring your old life with you
Nobody starts from zero. 3D artists know scenes, light and materials: half of simulation. Game developers know physics engines and frame times. Mechanics know what really breaks. Teachers can explain. Nurses know what a hospital robot must never do. The stem of your T may already exist; this book builds the bar.
:::

## What the ads ask for

A sample of 70 public job ads from robotics, simulation and physical AI (end of 2026), sorted by what was a *must*. One ad can ask for several things. The counting was done by a program that looks for words, so read the numbers as "about".

```bars
Robotics in general | 45 | 45 of 70
Machine learning | 34 | 34
Simulation | 34 | 34
Pipelines and standards | 33 | 33
Teaching and showing | 33 | 33
Python | 30 | 30
Talking with partners | 28 | 28
Computer vision | 27 | 27
Robot learning | 20 | 20
Isaac Sim | 15 | 15
C++ | 12 | 12
ROS 2 | 12 | 12
Real robot hardware | 11 | 11
Linux | 10 | 10
```

And "nice to have": CUDA 21, Isaac Sim 16, C++ 13, AI tools and agents 13, robot learning 12, OpenUSD 10.

What surprises beginners:

- **Explaining is as frequent as machine learning.** Demonstrations, instructions and talks are a big part of the work.
- **CUDA is the most wanted extra.** Few have it, many wish for it.
- About 51 of the 70 name a university degree, but 68 of 70 write "or equivalent experience". Projects are how one shows equivalent experience.
- Many ads describe a dream person. Whoever fulfils about two thirds of the must-list has a good reason to apply.

::: warn A sample is not the world
Seventy ads from a few weeks are a small picture. Other countries and other months look different. Make your own table: read twenty ads for a job that you like, and make a stroke for each word. After an hour you know more than any list in a book can tell you.
:::

## From beginner to senior

The job title often stays. What changes is **the size of the problem that you can be given**.

| | You are given ... | You give back ... | People ask you ... |
|---|---|---|---|
| **Beginner** | a task: "Add this sensor." | a working part with a test | "Is it finished?" |
| **Engineer** | a problem: "The robot loses its place in the hall." | the cause, a solution, a number | "How did you solve it?" |
| **Senior** | a goal: "It must run for a week without help." | a plan, the risks, the work of several people | "What should we do?" |
| **Staff, principal** | a fog: "Should we build humanoids at all?" | a clear question, a direction for several teams | "What should we *not* do?" |

A senior is not a person who knows all answers. It is a person who **finds out what the question is**, says early what could go wrong, and makes the others better.

```python
problems = {                                                      # what each step typically adds
    "beginner": ["does the task", "asks when stuck for an hour", "writes a test"],
    "engineer": ["finds the cause, not only the symptom", "measures before and after", "explains the choice"],
    "senior":   ["says what is risky before it happens", "leaves things out on purpose", "makes others faster"],
}
def where_am_i(answers):
    """answers: how many of the last ten pieces of work showed each habit"""
    for level, habits in problems.items():
        share = sum(answers[h] for h in habits) / (10 * len(habits))
        print(f"{level:9s} {'#' * round(20 * share):20s} {100 * share:3.0f}%   weakest: {min(habits, key=answers.get)}")
where_am_i({"does the task": 10, "asks when stuck for an hour": 5, "writes a test": 7,
            "finds the cause, not only the symptom": 6, "measures before and after": 3, "explains the choice": 6,
            "says what is risky before it happens": 2, "leaves things out on purpose": 1, "makes others faster": 3})
```
```out
beginner  ###############       73%   weakest: asks when stuck for an hour
engineer  ##########            50%   weakest: measures before and after
senior    ####                  20%   weakest: leaves things out on purpose
```

Put in your own numbers, honestly, each three months. The weakest habit of your *own* level is the best next exercise, not the shiny one two levels higher.

## Which chair first?

| If you love ... | start as ... | first project from chapter 70 |
|---|---|---|
| pictures, scenes, light | simulation, technical artist | 17, 19, 28 |
| maths and exact movement | motion and control | 1, 3, 9 |
| watching things learn | robot learning | 7, 21, 22 |
| repairing and soldering | embedded, field engineer | 2, 25, 26 |
| finding faults | test and safety | 29, 30 |
| explaining and people | solutions, developer relations | 27 and a good film |
| speed, speed, speed | performance | 26, then chapter 37 |

::: try The two-colour T
Draw a big T. Write your deepest skill into the stem. Write eight other fields of this book into the bar. Colour green what you could explain for five minutes *without notes*, yellow what you have heard of. In three months take a second sheet and compare.
:::

::: nv
In the NVIDIA world the same chairs have their own workshops: *Isaac Sim, Omniverse and OpenUSD* (simulation, artists), *Isaac Lab, Newton, GR00T, Cosmos* (learning), *Isaac ROS, cuRobo, Jetson* (software, control, embedded), *CUDA, Warp, TensorRT* (performance), *Halos* (safety), *OSMO* (infrastructure). Whoever knows one workshop deeply and can walk through the others is useful in many companies that use these tools.
:::

::: job
**"Where do you see your strength?"** Name the stem of the T with *one proof*: "Simulation. I built a scene with 40 checked objects; the detector trained in it found 91% on real photos." Then name one place in the bar that you are working on right now. A true small number is stronger than "I am passionate about robots".
:::

::: can
- I can name twelve jobs around a robot and what each does.
- I can explain the T shape and draw my own.
- I can say what changes from beginner to senior.
- I can make my own table from public job ads.
:::

::: quiz
Q: A new colleague solves each task quickly but the same fault returns each month. Which step is missing?
A: To find the cause and not only the symptom. This is the step from beginner to engineer.
Q: Why is "leaves things out on purpose" a senior habit?
A: Time and attention are limited. Who chooses what is *not* done protects the things that matter.
Q: You fulfil seven of ten points of an ad. What now?
A: Two thirds is a good reason to apply. Show a project for the strongest points and a plan for the missing ones.
Q: What does a technical artist in simulation need besides beautiful models?
A: Correct sizes, weights, friction and collision shapes: the thing must behave right as well as look right.
:::
