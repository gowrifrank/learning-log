# The big word list
> All the difficult words in one place, each in one simple sentence. The number is the chapter where it lives.

::: story The dictionary of Bolt
Tara makes a tiny dictionary for Bolt. "**Torque**," she writes, "*is how hard you turn.* **Sensor**: *is how you notice.* **Failure**: *is how you learn.*"

"The last one is not a robot word," says her brother.

"It is the most important robot word," says Tara.
:::

## Body and movement

| Word | In one sentence | Ch. |
|---|---|---|
| **Actuator** | A part that moves something: motor, piston, muscle wire. | 3 |
| **Backdrivable** | You can push the robot's arm by hand and the motor gives way. | 3 |
| **Backlash** | The small play between gear teeth when the direction changes. | 3 |
| **Centre of mass** | The point where you could balance the whole robot on a fingertip. | 14 |
| **Capture point** | The place where you must step to come to rest. | 53 |
| **Cost of transport** | Energy for moving one newton of weight one metre. | 52 |
| **CPG** | A small rhythm maker that produces the beat of the steps. | 56 |
| **Degree of freedom (DoF)** | One way in which something can move by itself. | 2 |
| **End effector** | What sits at the end of the arm: hand, gripper, welding tool. | 2 |
| **Gait** | The pattern in which legs step: walk, trot, tripod. | 21, 55 |
| **Harmonic drive** | A very exact gear with almost no play, through a flexible ring. | 3 |
| **Impedance control** | The robot behaves like a spring of chosen stiffness. | 16 |
| **Inertia** | How stubborn a thing is when you want to start, stop or turn it. | 14 |
| **Jacobian** | Table that turns joint speeds into hand speeds. | 13 |
| **Jerk** | How suddenly the acceleration changes. | 17 |
| **Kinematics** | Describing movement without asking about forces. | 11, 12 |
| **LQR** | The best simple controller for a linear system with a square cost. | 16 |
| **MPC** | Plan ahead, do the first step, plan again. | 16 |
| **PID** | Controller from error, collected error and speed of the error. | 15 |
| **Quasi-direct drive** | A strong motor with a small gear, soft and fast; typical in legs. | 3 |
| **Quaternion** | Four numbers for a rotation, without bad places. | 7 |
| **SE(3)** | All ways to place a rigid thing in space: where and how turned. | 8 |
| **Singularity** | A pose in which one direction of the hand is lost. | 13 |
| **Torque** | How hard you turn; force times distance. | 3, 14 |
| **Under-actuated** | Fewer motors than ways to move, for example a drone. | 58 |
| **Whole-body control** | All joints together serve several goals: balance, hands, view. | 54 |
| **Workspace** | All places that the hand can reach. | 11 |
| **ZMP** | The point under the foot at which the ground pushes back without tipping. | 53 |

## Seeing and finding

| Word | In one sentence | Ch. |
|---|---|---|
| **6-DoF pose** | Where a thing is and how it is turned: three plus three numbers. | 23 |
| **AprilTag** | A square black-and-white sign that a camera can measure exactly. | 22 |
| **BEV** | The world seen from above, put together from many cameras. | 60 |
| **Bundle adjustment** | Moves cameras and points until all pictures fit together. | 25 |
| **Calibration** | Measuring the errors of a sensor in order to remove them. | 22 |
| **Costmap** | A map with a price for each place; near the wall is expensive. | 20 |
| **Depth camera** | A camera that tells the distance for each pixel. | 4, 22 |
| **Encoder** | A sensor that measures the angle of a joint. | 4 |
| **Extrinsics, intrinsics** | Where the camera is; what its lens does. | 22 |
| **Factor graph** | A net of guesses joined by measurements, solved all together. | 24, 25 |
| **Gaussian splatting** | A scene made of millions of small coloured clouds. | 25, 50 |
| **IMU** | Feels turning and acceleration, like your inner ear. | 4, 24 |
| **Kalman filter** | Guess, measure, mix; each according to trust. | 24 |
| **Lidar** | Measures distances with laser light. | 4 |
| **Loop closure** | "I have been here before!" The map is put straight. | 25 |
| **Occupancy grid** | A map of small squares: free, full or unknown. | 25 |
| **Odometry** | Counting your own steps to know where you are. | 20, 25 |
| **Particle filter** | Many guesses at once; good ones multiply. | 24 |
| **Segmentation** | Colouring each pixel by the thing to which it belongs. | 23 |
| **SLAM** | Drawing the map and finding oneself on it at the same time. | 25 |
| **Visual servoing** | Steering the hand directly by what the camera sees. | 22 |

## Learning

| Word | In one sentence | Ch. |
|---|---|---|
| **Ablation** | Take a part out and see if it was important. | 74 |
| **Action chunk** | Several future actions given at once. | 32, 47 |
| **Backpropagation** | Passing the blame for an error back through the network. | 9, 29 |
| **Behaviour cloning** | Learning to copy: this picture, this action. | 32 |
| **DAgger** | The expert corrects the robot in situations into which *it* got itself. | 32 |
| **Diffusion policy** | Makes actions out of noise, step by step, and chooses one clear way. | 32 |
| **Distillation** | A small network learns from a big one. | 34, 46 |
| **Domain randomisation** | Change the simulation so much that reality is one more variant. | 34 |
| **Embodiment** | The particular body: arm, dog, humanoid. | 47 |
| **Epoch** | Once through all examples. | 29 |
| **Fine-tuning** | Training a finished model a little more for your own task. | 33, 47 |
| **Flow matching** | Learning the arrows that lead from noise to a good answer. | 33 |
| **Foundation model** | A big model trained on very much, the base for many tasks. | 33 |
| **Gradient** | The direction in which it goes uphill fastest. | 9 |
| **Loss** | A number for how wrong it was. | 29 |
| **Observation** | What the policy may see. | 31 |
| **Overfitting** | Learned by heart instead of understood. | 29 |
| **Policy** | The rule: what I see → what I do. | 31 |
| **PPO** | A careful kind of learning by trying, the workhorse for walking. | 31 |
| **Residual policy** | A small learned correction on top of a classic controller. | 34 |
| **Reward** | Points for good behaviour. | 31 |
| **Seed** | The start number of chance, so that one can repeat a run. | 35 |
| **Sim-to-real gap** | What is different outside the simulator. | 34 |
| **Teleoperation** | A person moves the robot from a distance, for work or for data. | 32, 54 |
| **Token** | A small piece of text, picture or movement for a transformer. | 33 |
| **Transformer** | A network in which each piece can look at each other piece. | 30, 32 |
| **VLA** | Vision, language, action: sees, hears, acts. | 33, 47 |
| **World model** | Dreams how the world goes on after an action. | 33, 48 |

## Simulation and tools

| Word | In one sentence | Ch. |
|---|---|---|
| **Articulation** | Bodies joined by joints that the engine solves as one. | 42 |
| **Collider** | The simple invisible shape with which physics calculates. | 40, 50 |
| **Container** | A box with a program and everything that it needs. | 26, 49 |
| **CUDA** | NVIDIA's way to program its graphics cards for calculations. | 37 |
| **Digital twin** | A model that stays connected to the real thing. | 50 |
| **DDS** | The post office below ROS 2. | 27 |
| **Isaac Lab** | Framework for robot learning in thousands of parallel worlds. | 43 |
| **Isaac Sim** | Robot simulator with physics, sensors and pictures. | 40 |
| **Kernel** | A small function that runs on the GPU thousands of times at once. | 37 |
| **Latency** | The time from the question to the answer. | 28, 46 |
| **MJCF, URDF** | Two file formats that describe a robot's body. | 2, 11 |
| **MuJoCo** | A physics engine much loved in research. | 42 |
| **Newton** | Open GPU physics engine for robots, built on Warp. | 42 |
| **Node, topic, action** | Program, stream and long task in ROS 2. | 27 |
| **ONNX** | A file format for networks that many programs understand. | 46 |
| **OpenUSD** | Language for scenes, built from layers. | 38 |
| **PhysX** | The physics engine at the heart of Isaac Sim. | 42 |
| **Prim** | One thing in an OpenUSD scene. | 38 |
| **Profiler** | A stopwatch for each part of a program. | 37 |
| **Quantisation** | Storing numbers with fewer digits to be faster. | 46 |
| **Replicator** | Makes artificial labelled pictures in Isaac Sim. | 41 |
| **ROS 2** | The common language of robot programs. | 27 |
| **RTX** | Pictures by following rays of light, computed very fast. | 39 |
| **SimReady** | 3D things that also behave correctly. | 50 |
| **Solver** | The part of the engine that finds the contact forces. | 42 |
| **Synthetic data** | Examples that were computed, not photographed. | 41 |
| **TensorRT** | Makes networks fast on NVIDIA hardware. | 46 |
| **Warp** | Python functions that run on the graphics card. | 37 |

## Work, tests and safety

| Word | In one sentence | Ch. |
|---|---|---|
| **Benchmark** | The same exam for everybody. | 35 |
| **Bottleneck** | The narrowest place; only there is it worth pushing. | 50, 73 |
| **CI** | A computer that tests each change by itself. | 28 |
| **Cobot** | A robot that may work next to people. | 51, 61 |
| **Confidence interval** | The range in which the truth probably lies. | 10, 35 |
| **Data flywheel** | Failures become data, data become better robots. | 35, 73 |
| **Edge case, long tail** | Rare things, of which there are endlessly many kinds. | 73 |
| **Emergency stop** | The red button that always works, without a computer. | 51 |
| **Fail-safe** | When something breaks, it breaks to the safe side. | 51 |
| **Hardware in the loop** | The real computer is tested on a simulated robot. | 28, 45 |
| **MTBF** | Average time between two failures. | 28 |
| **OEE** | Share of the time in which a machine makes good parts at full speed. | 50 |
| **Protective stop** | A stop by itself when somebody comes too near. | 51 |
| **Redundancy** | Two of something, in case one breaks. | 51 |
| **Risk assessment** | What can happen, how bad, how often, what do we do? | 51 |
| **Takt time** | The beat of the line: one part each ... seconds. | 50 |
| **Watchdog** | A guard that acts when a sign of life is missing. | 28 |

## Letters that all robot people use

| Letters | Meaning |
|---|---|
| *q, q̇, q̈* | joint angles, joint speeds, joint accelerations |
| *x* | place of the hand, or the state of a system |
| *u* | what we command: torque, push, steering |
| *τ* (tau) | torque |
| *J* | Jacobian |
| *R, T* | rotation, full placement (rotation + shift) |
| *θ* (theta) | an angle; in learning: all the numbers in a network |
| *π* (pi) | a policy, in reinforcement learning |
| *γ* (gamma) | how much later rewards count |
| *σ* (sigma) | spread, uncertainty |
| *Δt* | one small step of time |
| *μ* (mu) | friction number, or an average |

::: try Three words a day
Take three words each morning. In the evening explain each of them to somebody, *without* using another word from this list. After two months you speak robot.
:::

::: quiz
Q: What is the difference between a policy and a world model?
A: A policy says what to do. A world model says what will happen.
Q: Calibration, estimation, control: which question does each answer?
A: "How wrong is my sensor?", "Where am I?", "What do I do now?"
Q: Name three words from the list that you could not explain this morning.
A: Only you can know the answer. Write them on three cards.
:::
