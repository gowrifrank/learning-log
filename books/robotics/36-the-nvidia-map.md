# The NVIDIA map
> Twenty names, three computers, one loop. After this chapter you know where every name belongs.

::: story The kitchen with too many labels
Tara visits a hotel kitchen. Every pot, shelf and machine has a label: *mise*, *pass*, *garde manger*, *salamander*. She is lost.

Then the cook says: "Forget the names. There are three places. **Here we learn recipes. Here we practise. There we serve guests.** Now each label belongs to one of them."

NVIDIA's robot world has just as many labels. And also only three places.
:::

## Three computers

NVIDIA itself explains physical AI with **three computers**. This is the most useful picture of the whole part, so learn it by heart.

```layers
1 · The school (training) | DGX and cloud GPUs | big networks learn here for days: GR00T, Cosmos, your policies
2 · The playground (simulation) | RTX PRO servers and RTX workstations | Omniverse, Isaac Sim, Isaac Lab: robots practise, sensors are drawn, data is made
3 · The robot itself (running) | Jetson | the trained network runs on board, many times a second, without asking the internet
```

And the loop between them:

```flow
Collect | demonstrations, sensor logs
Multiply | simulation and world models make more data
Train | on many GPUs
Test | in simulation, with numbers
Deploy | on the Jetson in the robot
~ the robot's failures become tomorrow's data
```

Almost every product in this part is a helper for one arrow of this loop.

## Every name in one table

| Name | One plain sentence | Place | Chapter |
|---|---|---|---|
| **CUDA** | The language and tools that let programs use the GPU | all three | 37 |
| **Warp** | Write GPU simulation code in Python | 2 | 37 |
| **OpenUSD** | The file format for whole 3D worlds (open, not only NVIDIA) | 2 | 38 |
| **Omniverse** | Libraries to build apps and simulations on USD, with real light | 2 | 39 |
| **Isaac Sim** | The robot simulator: robots, sensors, ROS 2, synthetic data | 2 | 40, 41 |
| **PhysX, Newton** | Physics engines: gravity, joints, contact | 2 | 42 |
| **Isaac Lab** | Train robot policies with thousands of copies at once | 1 + 2 | 43 |
| **cuRobo / cuMotion** | Plan arm movements on the GPU in milliseconds | 2 + 3 | 44 |
| **Isaac ROS** | Ready GPU parts for ROS 2: seeing, mapping, moving | 3 | 45 |
| **Jetson, JetPack** | The robot's small computer and its software | 3 | 46 |
| **TensorRT** | Makes a trained network run fast | 3 | 46 |
| **Isaac GR00T** | Open foundation models for humanoid robots | 1 → 3 | 47 |
| **Cosmos** | World models: imagine, check and describe videos of the world | 1 + 2 | 48 |
| **OSMO** | Runs a long pipeline over many computers | all three | 49 |
| **Isaac Lab-Arena** | Build test worlds and measure policies fairly | 2 | 49 |
| **Isaac Capture** | Record demonstrations from people and robots | 1 | 49 |
| **Mega, SimReady** | Whole factories as digital twins; assets that behave right | 2 | 50 |
| **Halos** | Safety system: tools, rules and hardware | all three | 51 |

::: key
When you hear a new NVIDIA name, ask two questions: **Which of the three computers?** and **Which arrow of the loop?** Then you have understood 80% of it.
:::

## How the pieces sit on each other

```layers
Your robot application | what the customer sees
Models | GR00T · Cosmos · your own policies
Robot tools | Isaac Lab · Isaac Sim · Isaac ROS · cuMotion
World and physics | Omniverse libraries · OpenUSD · RTX · PhysX · Newton
Computing libraries | CUDA · Warp · TensorRT · PyTorch on top
Hardware | DGX · RTX · Jetson
```

A beginner uses the top. An expert knows two layers further down, because errors come from there.

## Follow one task through the whole map

**Task: a humanoid shall take a box from a shelf.**

1. The shelf and the box are modelled as **OpenUSD** with weight and friction (**SimReady**).
2. **Isaac Sim** loads the robot (from its URDF) and the shelf. Cameras and lidar are simulated.
3. A person shows the task twenty times with an XR headset (**Isaac Capture**).
4. **Isaac Lab Mimic** turns 20 demonstrations into 1,000. **Cosmos** changes kitchens, light and materials in the videos.
5. A **GR00T** model is fine-tuned with this data on a **DGX**. **OSMO** starts the steps in the right order.
6. **Arena** tests the policy in 500 different scenes and gives a success rate.
7. The network is exported, made fast with **TensorRT** and runs on **Jetson Thor**.
8. **Isaac ROS** delivers the camera pictures and the robot's own position.
9. **Halos** parts and an independent safety controller watch over people nearby.
10. Failed grasps are recorded and go back to step 3.

If you can tell this story freely in three minutes, you already sound like someone who has worked with it.

## What is open, what is not?

Much of the software is open source today. Examples (December 2026): Isaac Sim and Newton under Apache 2.0, Isaac Lab under BSD-3, Warp and cuRobo under Apache 2.0, GR00T code under Apache 2.0. **Weights** of models often have their own licence. Read the licence before you put something into a product: "open" can mean *look*, *use* or *sell*.

::: warn Names change quickly
In this field a name lives about two years. "Isaac Gym" became Isaac Lab. "Orbit" became Isaac Lab. "Isaac Teleop" is now part of Isaac Capture. The **ideas** in chapters 1 to 35 stay. Always check the live page before you install: every version in this book is as of December 2026.
:::

## What do you need at home?

| You have | You can do |
|---|---|
| Any laptop | Everything in chapters 1–35, ROS 2, Warp on the CPU, MuJoCo, USD files |
| Laptop + cloud | Isaac Sim and Isaac Lab in the browser (Isaac Launchable, no installation) |
| RTX card, 16 GB or more | Isaac Sim, Isaac Lab, small policies |
| RTX card, 24 GB or more | also inference with GR00T-size models, larger scenes |
| 40 GB or more, or the cloud | fine-tuning of foundation models |
| Jetson Orin Nano Super | the third computer: real cameras, real motors |

Do not wait for the big card. Most ideas in this book run on a small laptop.

::: job
**"Explain NVIDIA's three-computer solution."** Training computer (DGX), simulation computer (Omniverse on RTX), on-board computer (Jetson). Then the sentence that shows understanding: *"They form a loop: the robot's failures come back as data and test scenes, so the three are only useful together."*
:::

::: can
- I can draw the three computers and the loop.
- I can put twelve product names into the right place.
- I can tell the box-from-shelf story from data to safety.
:::

::: quiz
Q: What are the three computers?
A: One for training (DGX), one for simulation (Omniverse on RTX), one on board the robot (Jetson).
Q: Is OpenUSD an NVIDIA product?
A: No. It is an open format that began at Pixar and is looked after by the Alliance for OpenUSD. NVIDIA builds on it.
Q: Isaac Sim or Isaac Lab: which one do you use to train a walking policy with 4,096 robots?
A: Isaac Lab. Isaac Sim is the general simulator with sensors, ROS 2 and synthetic data.
Q: Which part runs the trained network fast on the robot?
A: TensorRT, on a Jetson.
Q: Why is it a loop and not a line?
A: The robot meets situations nobody trained. They become new data and new tests.
:::
