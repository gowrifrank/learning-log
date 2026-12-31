# How to read this book
> Five levels, one small robot called Bolt, and a promise: no word is used before it is explained.

::: story Tara and the shoebox
Tara is ten. One rainy afternoon she glues four bottle caps to a shoebox and writes BOLT on the side. "This is my robot," she says.

Her grandfather, who once repaired radios, looks at it for a long time. "It has a body," he says. "Can it **feel** anything? Can it **think**? Can it **do** anything?"

"Not yet," says Tara.

That "not yet" is this whole book. In every chapter Bolt gets one new ability. Bolt gets wheels, then an arm, then two legs, four legs, six legs, even wings. By the last page Bolt can learn in a simulated world with thousands of copies of itself, and then walk (or fly) out into the real one.
:::

You are Tara. You need no engineering degree to start. You need curiosity, a computer, and the habit of trying things instead of only reading them.

## What the two big words mean

- **Robotics** is building machines that sense, decide and move.
- **Physical AI** is artificial intelligence that must act in the real world, with weight, friction, delays and people around. A chatbot can be wrong and say sorry. A robot arm that is wrong breaks a cup, or a finger.

A chatbot lives in text. Physical AI lives in physics. That is why this book teaches both: how bodies move, and how they learn.

## The five levels

| Level | You are | Parts | At the end you can… |
|---|---|---|---|
| 1 | Curious | What is a robot? | explain any robot you see by its body, senses, muscles and brain |
| 2 | Builder | The maths you need | say where a gripper is and which way it points, with numbers |
| 3 | Engineer | Moving, seeing, software | write a controller, a planner, a Kalman filter and a ROS 2 node |
| 4 | Specialist | Robots that learn, the NVIDIA world, robots of every shape | train a policy in simulation, prepare it for a real robot, and explain how humanoids, robot dogs, spiders, drones and boats move |
| 5 | Expert | Thinking like an expert | design a whole system, defend it in front of experts, read new research |

## How each chapter works

1. A **story** gives you the picture first. Pictures stay in the head longer than formulas.
2. The **idea** in plain words, with a table or a drawing.
3. A little **maths**, always with a sentence that reads it aloud.
4. **Code that runs.** The Python programs in this book were run before printing. The grey box marked *prints* is what they really printed.
5. An **I can…** list. Tick only what you can do with the book closed.
6. A **quiz**. The answers wait at the end of the book, so that you do not see them by accident.

::: key The one rule
Do not go on because you *read* a chapter. Go on because you can *explain* it to a ten-year-old in one minute. If you cannot, read the story again and draw it on paper.
:::

## The signs in this book

| Sign | What it is for |
|---|---|
| 📖 Story | the idea as something you can see |
| 🛠️ Try it | do this now, ten minutes or less |
| 🔑 Remember this | the sentence to keep |
| ⚠️ Watch out | the mistake that almost everybody makes |
| 🟩 In the NVIDIA world | where this idea lives in NVIDIA's tools |
| 💼 In the interview | how the question is asked and what a good answer has |
| 🗣️ Say it out loud | close the book and talk |

## What you need

| For | You need | If you do not have it |
|---|---|---|
| Parts 1 to 5 | any laptop with Python 3.12 and NumPy | a free online notebook works too |
| Part 6, learning | the same; small networks train on a normal processor | — |
| Part 7, NVIDIA tools | an NVIDIA RTX graphics card. Isaac Sim 6.3 asks for 16 GB of graphics memory as the minimum | a cloud computer by the hour, or read now and run later |
| Part 8, robots of every shape | any laptop: every walking, flying and swimming example is a small Python program | — |
| A real robot | nothing at first. Later a small hobby arm such as the SO-101 | the simulator is your robot |

To run the examples:

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh   # installs "uv", a fast Python manager
mkdir bolt && cd bolt
uv venv --python 3.12
uv pip install numpy
source .venv/bin/activate
python my_program.py
```

New to Python? The sister book, **Python From Zero**, starts at "what is Python". Read its first twenty chapters next to parts 1 and 2 of this one.

## A one-year reading plan

| Weeks | Read | Build |
|---|---|---|
| 1–4 | parts 1 and 2 | the two-joint arm on paper and in Python |
| 5–12 | parts 3 and 4 | your own PID, planner and Kalman filter |
| 13–16 | part 5 | a ROS 2 robot in simulation, on GitHub |
| 17–26 | part 6 | reinforcement learning and imitation learning from scratch |
| 27–36 | part 7 | a policy trained in Isaac Lab, tested honestly, with a report |
| 37–44 | part 8 | one walking and one flying robot in simulation; pick the shape that you love |
| 45–52 | part 9 | two strong projects, explaining them well, one contribution to open source |

One hour a day is enough to follow it. Two hours make it comfortable. A missed week moves the plan; it does not end it.

::: warn The three traps
- **Watching instead of doing.** Ten videos about PID teach less than one PID that you broke and repaired.
- **Collecting tools.** Names of tools change every year. Frames, feedback, probability and honest testing do not.
- **Waiting until you feel ready.** Start projects when you understand about 60%. The project teaches the rest.
:::

::: say One minute
Tell somebody what physical AI is, how it differs from a chatbot, and which level you want to reach first.
:::

::: quiz
Q: What are the three things grandfather asked about Bolt, in robot words?
A: Can it feel (sensing), can it think (deciding), can it do something (acting). Together: sense, think, act.
Q: Why is a mistake of a physical AI more serious than a mistake of a chatbot?
A: Its output is movement in the real world. It can break things or hurt people, and it cannot be taken back.
Q: When may you go on to the next chapter?
A: When you can explain this one in simple words with the book closed.
:::
