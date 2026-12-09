# Tech Map: From Basics to Hero

> A living document. It groups about 250 topics into **12 tracks**, puts them in an order where each one builds on the last, and shows how they connect.
> We rewrite it as we learn: each finished lesson gets ticked ✅ and its notes go into the track.
> Started 30 Nov 2026 · **Version 5 (9 Dec 2026): rewritten.** The 2026 research topics and the v2 topics from my own sources ([Topics From My Own Sources](tech-topics-from-my-sources.md) §15–26) now sit inside their tracks, each with a one-line explanation. The ground-up AI book is [AI From Scratch](ai-from-scratch.md) ("AFS ch N" below).

---

## 0. How to use this map

- **Python stays the daily habit.** This map runs *alongside* it, **at my own pace**. Do one lesson at a time, from top to bottom.
- Every track has the same parts: **in one line** · **why for me** · **needs / leads to** · a **topic table** · three **milestones**.
- In the tables, **🆕** = added on 9 Dec 2026 (2026 research or my own sources). Everything else was on the original list or added to connect it.
- **Aim** is how far I need to go for a Robotics & Physical AI role:
  - 🟢 **Basics**: I can explain it to a friend.
  - 🟡 **Working**: I can use it in a project.
  - 🔴 **Hero**: I can design with it and teach it on camera.
- **⭐ = core to my job** (Omniverse / Isaac Sim / digital twin / solutions architect). **○ = general knowledge**: basics only unless I need more.
- After every lesson, answer the **explain-back questions** in my own words. If I can't, I read it again.
- Facts about products change fast. Anything marked (verify) needs a fresh check before I rely on it.

---

## 1. The big picture: how everything connects

Almost every topic sits somewhere on this stack. I **use** the higher layers in my job. Knowing the lower layers is what lets me design whole systems: that's what makes someone an architect.

```
 ┌───────────────────────────────────────────────────────────────┐
 │ 9  INDUSTRY SOLUTIONS   factory planning · virtual            │
 │    commissioning · MES/SCADA/PLM/IoT · live operational twins │
 │    · factory-operations agents (FOX) · inspection agents      │
 ├───────────────────────────────────────────────────────────────┤
 │ 8  PHYSICAL AI          robots · Isaac Sim / Isaac Lab · RL · │
 │    robot foundation models (GR00T, π, Skild) · sim ↔ real ·   │
 │    robot safety (Halos)                                       │
 ├───────────────────────────────────────────────────────────────┤
 │ 7  SIMULATION & 3D      OpenUSD · Kit · RTX · PhysX · Newton ·│
 │    Warp · CAD→USD · LODs/instancing · scans → NuRec / 3DGS    │
 ├───────────────────────────────────────────────────────────────┤
 │ 6  AI APPLICATIONS      LLMs · context engineering · RAG ·    │
 │    agents · MCP · coding agents · NemoClaw / OpenShell        │
 ├───────────────────────────────────────────────────────────────┤
 │ 5  AI / ML MODELS       ML → deep learning → transformers ·   │
 │    reasoning models · world models (Cosmos) · local models    │
 ├───────────────────────────────────────────────────────────────┤
 │ 4  SOFTWARE             Python · C++ · APIs · Docker · system │
 │    design · Git · packaging · Blender/Kit scripting           │
 ├───────────────────────────────────────────────────────────────┤
 │ 3  ACCELERATED COMPUTE  CUDA · CUDA-X · Warp · TensorRT ·     │
 │    profiling · unified memory (DGX Spark)                     │
 ├───────────────────────────────────────────────────────────────┤
 │ 2  DATA CENTRE & FABRIC NVLink · InfiniBand · Ethernet ·      │
 │    BlueField DPUs / DOCA · storage · power & cooling          │
 ├───────────────────────────────────────────────────────────────┤
 │ 1  HARDWARE             electronics · CPU/GPU/TPU/NPU ·       │
 │    memory · embedded (ESP32, Jetson) · VLSI · Verilog         │
 └───────────────────────────────────────────────────────────────┘
```

**Seven threads that run through many layers** (look for these: they are the "aha" links):

| Thread | Where it shows up |
|---|---|
| **Parallelism** (do many things at once) | GPU cores (1) → NVLink (2) → CUDA / Warp (3) → training big models (5) → thousands of robots training at once in Isaac Lab (8) |
| **Moving data is the bottleneck** | RAM vs VRAM (1) → PCIe / NVLink (2) → unified memory (3) → LLM speed and context size (5, 6) → streaming a live twin (9) |
| **Simulation makes AI** | Omniverse and Replicator make synthetic data and practice worlds (7) → it trains models (5) → models run in robots (8) |
| **Real ↔ sim, both ways** 🆕 | Scans and NuRec bring the real world into USD (7) → policies trained there go back to real robots (8) → live IoT data keeps the twin in step (9) |
| **APIs and protocols glue everything** | REST (4) → MCP lets a model call tools (6) → OPC UA / MQTT connect machines (9) |
| **Agents need guardrails** 🆕 | Sandboxes (OpenShell) and autonomy levels (6) → DPU watchdogs (Sentry) (2) → robot safety (Halos) (8) |
| **Budgets everywhere** 🆕 | Triangle budgets and LODs (7) → VRAM budgets for models (1, 5) → token budgets for agents (6) |

---

## 2. Cleaning up the list

| On my list | What it really is |
|---|---|
| Generative AI / Gen AI · AI Agent / Agentic AI · Point Cloud / Pointcloud · Parallel Computing (×2) · Artificial Intelligence (×2) | Same topic, merged |
| **Nvidia SLI** | Old way to join 2 gaming GPUs. **Discontinued**, replaced by NVLink. History only (1 paragraph). |
| **Nvidia Spark** | **DGX Spark**: a small desktop AI computer where the CPU and GPU **share one pool of memory** ("unified memory") |
| **Kepwire** | **Kepware (KEPServerEX)**: reads data from PLCs and machines and serves it over **OPC UA** / MQTT |
| **Cuopt Otnxt** | **NVIDIA cuOpt**: open GPU optimiser for routes, schedules and dispatch |
| **Idleworks** | **idealworks**: BMW-founded maker of the iw.hub AMR and the AnyFleet fleet manager |
| **Newton** | Open physics engine for robot learning (NVIDIA + Google DeepMind + Disney Research), built on **Warp** |
| **"Claws"** 🆕 | Family name for open agent runtimes: **OpenClaw** (the harness), **NemoClaw** (NVIDIA's blueprint), **RoboClaw / ROSClaw** (agents driving robots) |
| **Copperclad** 🆕 | Not found in research: spelling to confirm |
| Claude Code / OpenAI / GenAI **project structure** | How to lay out folders, configs, prompts and memory files in an AI repo |

---

## 3. The 12 tracks, in learning order

Order rule: **foundations first, then whatever my job uses daily, then depth.**

| # | Track | Type | Needs first |
|---|---|---|---|
| T1 | How computers work | ○→⭐ | nothing |
| T2 | Software foundations (beyond Python) | ⭐ | T1, my Python |
| T3 | AI / ML foundations | ⭐ | T2 |
| T4 | LLMs, agents and working with AI | ⭐ | T3 |
| T5 | OpenUSD, Omniverse and the 3D asset pipeline | ⭐⭐ | T2 |
| T6 | Physics and simulation | ⭐ | T5 |
| T7 | Robotics and Physical AI | ⭐⭐ | T3, T6 |
| T8 | Industrial integration and operations | ⭐⭐ | T2, T5 |
| T9 | Accelerated computing (GPU, CUDA, Warp) | ⭐ | T1, T2 |
| T10 | Data centre and AI infrastructure | ○→⭐ | T9 |
| T11 | Architecture, safety and showing my work | ⭐ | most of the above |
| T12 | Chip design (VLSI, Verilog) | ○ | T1 |

---

### T1 — How computers work ○→⭐

**In one line:** what's inside the box (CPU, GPU, memory, storage) and how tiny switches add up to all of it.
**Why for me:** I pick GPUs, size RAM for big USD stages and models, and answer "why is this scene slow?".
**Needs:** nothing → **leads to:** T9 GPU programming, T10 data centres, T12 chips, robot electronics (T7).

| Topic | In one line | Aim |
|---|---|---|
| Digital electronics, CMOS | Transistors are on/off switches; gates combine them into adders and CPUs | 🟢 |
| CPU vs GPU vs TPU vs NPU | Few smart cores vs thousands of simple ones vs chips built for one kind of maths | 🟢 |
| RAM, VRAM, storage | Worktable, the GPU's own table, the pantry (Lesson 1) | 🟢 |
| Cache and memory bandwidth | How fast data reaches the cores; usually the real limit | 🟡 |
| C basics | The language closest to the hardware; helps read CUDA later | 🟢 |
| Embedded boards 🆕 | ESP32 (tiny Wi-Fi microcontroller), Jetson (small GPU computer for robots) | 🟡 |
| RTOS, ARM 🆕 | Operating systems that answer on time; the chip family in phones, Jetson and most robots | 🟢 |
| Analog and power electronics 🆕 | Batteries, motor drivers, voltage: what keeps my robot build from burning out | 🟢 |
| VRAM budgeting 🆕 | Will this scene or model fit my 24 GB? (AFS ch 11) | 🟡 |

- 🟢 Bits, gates, what the CPU, GPU, RAM and VRAM each do. **← Lesson 1 below**
- 🟡 Cache, bandwidth, why the GPU is fast for some jobs and slow for others; a little C; wire an ESP32 safely
- 🔴 Read a GPU spec sheet and predict where a workload will bottleneck

### T2 — Software foundations ⭐

**In one line:** everything beyond "Python that runs": tools, structure, services and teamwork.
**Why for me:** Kit extensions and Blender add-ons are Python; real integrations are APIs and services; tools others can use need packaging.
**Needs:** T1, my daily Python → **leads to:** T4 (agents are code), T5 (Kit), T8 (integration = APIs).

| Topic | In one line | Aim |
|---|---|---|
| Linux and the terminal | Where Isaac Sim, ROS 2 and servers live | 🟡 |
| Git and team workflows 🆕 | Branches, pull requests and reviews | 🟡 |
| Workstation setup 🆕 | Pick a Linux for Isaac Sim, ROS 2, Blender and Docker; write the setup down so it can be rebuilt | 🟡 |
| Networking basics | IP, ports, HTTP, TCP vs UDP | 🟢 |
| APIs: REST, FastAPI | One program asking another for data over HTTP | 🟡 |
| Other API styles 🆕 | GraphQL (ask for exact fields), gRPC (fast binary calls), WebSockets (live two-way), webhooks (call me back) | 🟢 |
| Databases | SQL tables, time-series DBs, vector DBs | 🟡 |
| Docker and Kubernetes | Pack an app with everything it needs; run many of them reliably | 🟡 |
| CLI tools 🆕 | Scripts with proper options (`argparse`, `click`) | 🟡 |
| Packaging 🆕 | Turn code into something `pip install` works on (`pyproject.toml`) | 🟡 |
| Debuggers and profilers 🆕 | Step through code; find where the time goes | 🟡 |
| Scripts → tool 🆕 | Wrap working scripts in a small UI or web page so others can use them | 🟡 |
| Blender Python (bpy) 🆕 | Add-ons, operators, side-bar panels, batch jobs | 🟡 |
| DSA with Python | My LeetCode work: patterns for solving problems | 🟡 |
| C++ | Speed and the robot/physics world (ROS 2, PhysX, Kit plugins) | 🟢→🟡 |
| System design, microservices | Split a big app into services; plan for failure | 🟡 |
| AI coding tools | Claude Code, Codex, Copilot, Cursor in a real repo (see T4) | 🟡 |
| Reading list 🆕 | Automate the Boring Stuff; Fluent Python ch 1–8 | 🟢 |

- 🟢 What an API is; client/server; HTTP GET/POST; JSON
- 🟡 A FastAPI service; a CLI tool installed with pip; a Blender batch add-on
- 🔴 Design a system on a whiteboard: services, data, scaling, failure handling

### T3 — AI / ML foundations ⭐

**In one line:** machines that learn rules from examples, from simple line-fitting to deep networks, plus the data work around them.
**Why for me:** Omniverse synthetic data trains these models; I need to speak the language and train small ones myself.
**Needs:** T2 → **leads to:** T4, T7. **Read:** AFS Parts 1–2 and 5.

| Topic | In one line | Aim |
|---|---|---|
| AI ⊃ ML ⊃ deep learning | Rules written → rules learned → learned by neural networks (AFS ch 1) | 🟢 |
| Data, features, labels | The fuel; train/test split; overfitting (AFS ch 2) | 🟢 |
| How learning works | Guess, measure the error, adjust; gradient descent (AFS ch 3) | 🟢 |
| Four ways to learn | Supervised, unsupervised, self-supervised, reinforcement (AFS ch 4) | 🟢 |
| Neural networks, backprop | Layers of tiny line-fitters; backprop says how to nudge each weight (AFS ch 5) | 🟡 |
| Maths for AI | Vectors, matrices, probability, gradients | 🟡 |
| NumPy, pandas, scikit-learn | Number arrays, tables, classic ML in Python | 🟡 |
| PyTorch | The main deep-learning library | 🟡 |
| Computer vision | Detection, segmentation, pose (AFS ch 6) | 🟡 |
| Transformers | Tokens, embeddings, attention (AFS ch 7) | 🟢 |
| Reinforcement learning 🆕 | Learn a policy from reward by trial and error; PPO (AFS ch 16) | 🟡 |
| Learning from demonstrations 🆕 | Record a human doing it; train a model to copy (imitation learning) | 🟡 |
| Decision models 🆕 | Descriptive → predictive → prescriptive: forecast, optimise, test in the twin, act (AFS ch 17) | 🟡 |
| Streaming and time-series 🆕 | Anomaly detection, forecasting, predictive maintenance (AFS ch 18) | 🟡 |
| Mesh-generating models 🆕 | Whole mesh at once, or face by face like MeshGPT and PolyGen (AFS ch 30) | 🟢 |
| Text-to-motion, learning from video 🆕 | Models that turn words or human videos into robot or character motion | 🟢 |
| MLOps | Versions, retraining, monitoring of models in use | 🟢 |
| Data roles | Analyst, engineer, scientist, ML engineer: who does what | 🟢 |

- 🟢 AI ⊃ ML ⊃ deep learning; training vs inference; what a "model" file is
- 🟡 Train a small classifier; a tiny neural net in PyTorch; PPO on a Gym task
- 🔴 Fine-tune a model; explain loss, overfitting and evaluation on camera

### T4 — LLMs, agents and working with AI ⭐

**In one line:** large language models, how to use them well every day, and how to turn them into safe agents that act.
**Why for me:** "talk to your twin" assistants, pipeline agents and coding agents are where 3D and AI meet; and I use AI every day.
**Needs:** T3 → **leads to:** T8 (agents that read plant data), T5 (MCP for Omniverse). **Read:** AFS Parts 3, 4 and 8; then **AI Mastery** for depth.

| Topic | In one line | Aim |
|---|---|---|
| How an LLM is made | Pre-training, fine-tuning, RLHF, RL with verifiable rewards → reasoning models (AFS ch 8) | 🟢 |
| Tokens and cost 🆕 | Everything is counted in tokens; output and thinking cost most; long chats re-send everything (AFS ch 25) | 🟡 |
| Context window and handoff notes 🆕 | The model's desk; compaction loses details; memory lives in files (AFS ch 26) | 🟡 |
| Prompting and context engineering | Role, context, task, format, checks; choose what goes on the desk (AFS ch 9) | 🟡 |
| Choosing a model 🆕 | Smallest model that does the job; approved-model lists at work (AFS ch 27) | 🟡 |
| Saving tokens 🆕 | New chat per task, exact files, cropped logs (AFS ch 28) | 🟡 |
| Embeddings, RAG, vector search | Search my documents, then answer from them with sources (AFS ch 10) | 🟡 |
| Local AI 🆕 | Ollama on my RTX 4090; 4-bit quantisation; Nemotron, gpt-oss, Gemma (verify) (AFS ch 11) | 🟡 |
| Speech to text 🆕 | Whisper-style models, run locally | 🟢 |
| Fine-tuning (LoRA), NeMo | Extra training on my examples; NVIDIA's framework for it | 🟢→🟡 |
| Agents | Model + tools + memory in a think → act → observe loop (AFS ch 12) | 🟡→🔴 |
| MCP | A standard plug so any agent can use any tool server | 🟡 |
| LangGraph, agent frameworks | Libraries for multi-step agent graphs | 🟡 |
| Coding agents 🆕 | Claude Code, Codex, Antigravity: read the repo, edit, run, test (AFS ch 13) | 🟡 |
| Open agent harnesses 🆕 | Hermes Agent (memory, self-improving skills), OpenClaw | 🟢 |
| Agent sandboxes 🆕 | NVIDIA OpenShell controls an agent's files, network and credentials; NemoClaw = model + harness + OpenShell (AFS ch 14) | 🟢→🟡 |
| Autonomy levels 🆕 | A0 no AI → A5 runs with alarms; conductor pattern; shadow mode; humans keep irreversible steps (AFS ch 29) | 🟡 |
| Evals and batch testing 🆕 | Fixed test sets, scored by code, before and after every change (AFS ch 15) | 🟡 |
| Prompt-based CAD 🆕 | A model writes the CAD script from a description | 🟢 |

- 🟢 What an LLM does; tokens, context, model choice; the A0–A5 ladder
- 🟡 A RAG bot over my notes; an agent with 2 tools; an MCP server; an eval of my Job Agent
- 🔴 Design a multi-agent system with evals, guardrails, sandboxing and a clear autonomy level

### T5 — OpenUSD, Omniverse and the 3D asset pipeline ⭐⭐

**In one line:** the 3D world I already know as a user, now as code: USD scenes, Omniverse apps, and the pipeline from CAD or scans to a scene that runs in real time.
**Why for me:** this is my home turf. The gap is **coding it** and making it fast and repeatable.
**Needs:** T2 → **leads to:** T6, T7, T8.

| Topic | In one line | Aim |
|---|---|---|
| OpenUSD basics | Stage, prim, attribute, layer, reference, payload, variant | 🔴 |
| USD in Python (`pxr`) | Read, write and check scenes by code | 🔴 |
| Stage units and up-axis 🆕 | Metres-per-unit, Y-up or Z-up; a mismatch gives a 100× giant or a robot on its side | 🔴 |
| USD schemas 🆕 | Defining my own prim types and attributes | 🟡 |
| 3D maths | Transforms, matrices, quaternions | 🟡 |
| Kit SDK and extensions | Omniverse apps are Kit + extensions; I write extensions in Python (later C++) | 🔴 |
| Nucleus, Live Sync, Connectors | Shared storage and live links from DCC tools | 🟡 |
| CAD and scan formats 🆕 | STEP and JT (exact CAD), NWD and DWG (plant models), E57 (laser scans) | 🟡 |
| CAD → USD conversion 🆕 | Importers plus batch scripts that do hundreds of files the same way | 🔴 |
| Very large files 🆕 | Split by area, checkpoints, resumable jobs | 🟡 |
| 2D drawings → 3D 🆕 | Read positions from a 2D layout to place assets | 🟡 |
| Retopology 🆕 | Rebuild a mesh with fewer, cleaner faces; judge it by eye | 🔴 |
| LODs and triangle budgets 🆕 | Simpler versions for far away; a triangle limit per scene | 🔴 |
| Instancing 🆕 | One mesh, many copies: less memory, faster scenes | 🔴 |
| Simplifying and grouping parts 🆕 | Bolts → cylinders; find repeated and look-alike parts automatically | 🟡 |
| UVs, PBR maps 🆕 | Flatten surfaces for textures; base colour, normal, roughness, metallic, AO | 🟡 |
| OmniPBR and MDL 🆕 | Omniverse materials; binding a material to a prim | 🔴 |
| Automated texturing 🆕 | Scripts apply material templates and bind textures | 🟡 |
| Parametric assets, modular kits 🆕 | Objects built from numbers; tileable pieces with end caps | 🔴 |
| Asset versioning, libraries 🆕 | Keep versions; reuse across projects | 🟡 |
| SimReady specification 🆕 | NVIDIA's rules for sim-ready assets: physics, semantic labels, articulation data | 🔴 |
| Automated QA 🆕 | Scripts check assets and scenes against rules before anyone opens them | 🔴 |
| DCC plugins 🆕 | Add-ons for Blender, Maya, Substance that feed USD | 🟡 |
| RTX rendering | Real-time path tracing; what costs frame time | 🟡 |
| Replicator | Labelled synthetic images from my scenes | 🟡 |
| Cosmos 🆕 | World models: Predict (future video), Transfer (sim → photoreal variations), Reason (physical VLM) (AFS ch 19) | 🟡 |
| Point clouds and CloudCompare 🆕 | Clean, slice, thin millions of scan points | 🟡 |
| Surface reconstruction 🆕 | Points → mesh; trade smoothness against detail; scans miss hidden and shiny surfaces | 🟡 |
| Real-to-sim: NuRec, 3DGS 🆕 | Camera captures → Gaussian splats → USD scenes Isaac Sim can render (AFS ch 21) | 🟡 |
| Blueprints (e.g. Mega) | NVIDIA reference designs for factory and fleet twins | 🟡 |
| AOUSD | The alliance that standardises OpenUSD | 🟢 |
| Performance monitor 🆕 | A panel showing GPU load and frame time inside the app | 🟡 |

- 🟢 Stage, prim, attribute, layer, reference, payload in plain words
- 🟡 USD Python that converts and checks a batch of files; a Kit extension with a button; a Replicator dataset
- 🔴 Design the enterprise pipeline: CAD or scan → optimised SimReady USD → Nucleus → live twin, with automated QA

### T6 — Physics and simulation ⭐

**In one line:** making the virtual world behave like the real one, accurately enough to trust and fast enough to use.
**Why for me:** a twin is only as trustworthy as its physics; simulation roles ask for the science behind it.
**Needs:** T5, T9 → **leads to:** T7.

| Topic | In one line | Aim |
|---|---|---|
| Rigid bodies, colliders, joints 🆕 | Bodies that move, shapes that touch, links that hold them; articulation roots | 🔴 |
| Centre of mass and bounds 🆕 | Local vs world bounds; a moved pivot breaks physics | 🔴 |
| Conveyors and pushers 🆕 | Surface velocity and driven joints | 🔴 |
| Cables, ropes, cloth 🆕 | Chains of small bodies; real cloth vs scripted deformation | 🟡 |
| Physics callbacks, safe scripts 🆕 | Code every physics step; setup and teardown; read-only checks first | 🟡 |
| Debugging method 🆕 | Fresh scene, cause first, one change at a time | 🟡 |
| PhysX, Newton | NVIDIA's physics engine; the new open engine for robot learning | 🟡 |
| Warp, differentiable simulation 🆕 | GPU kernels in Python; gradients through the sim (AFS ch 24) | 🟡 |
| Other simulators 🆕 | MuJoCo, Gazebo, PyBullet: what each is good at | 🟢 |
| Discrete-event simulation | Jump from event to event (SimPy); very fast for flows and queues | 🟡 |
| Classical mechanics 🆕 | Lagrangian and multibody dynamics: joints and masses → equations of motion | 🟢→🟡 |
| Contact and friction models 🆕 | How a simulator decides what happens when things touch | 🟢 |
| FEM, deformables, CFD 🆕 | Soft bodies cut into small elements; fluids (OpenFOAM) | 🟢 |
| Numerical methods 🆕 | Time-stepping, solvers, model reduction, linear algebra | 🟢→🟡 |
| Co-simulation, SIL / HIL 🆕 | Simulink models or real controllers running against the sim | 🟢→🟡 |
| MATLAB, Simulink, COMSOL | Engineering tools for models of motors, controls and fields | 🟢 |

- 🟢 Rigid body vs articulation vs soft body; time step; continuous vs discrete-event
- 🟡 A conveyor line with pushers and callbacks that runs clean; a Warp kernel
- 🔴 Choose the right solver and settings for a problem and explain the trade-off

### T7 — Robotics and Physical AI ⭐⭐

**In one line:** robots that sense, think and act, trained and tested in simulation before they touch the real world.
**Why for me:** NVIDIA's biggest bet and my target role; my AMR, KUKA and Isaac Sim background fits.
**Needs:** T3, T6 → **leads to:** T8. **Read:** AFS Part 6.

| Topic | In one line | Aim |
|---|---|---|
| Sense → think → act | Sensors, a controller, actuators, in a loop | 🟢 |
| Robot description 🆕 | URDF / MJCF files and their checks | 🟡 |
| Kinematics | Forward (joints → hand position) and inverse (hand position → joints) | 🟡 |
| Control (PID) | Correct the error, a little at a time | 🟡 |
| ROS 2 | The message plumbing robots use | 🟡 |
| MoveIt 2 🆕 | Motion planning for arms in ROS 2 | 🟡 |
| SLAM and navigation, mobile bases 🆕 | Build a map, find yourself in it, drive | 🟡 |
| Sensors | Lidar, depth cameras, IMUs | 🟡 |
| OpenCV | Classic computer vision in Python | 🟡 |
| Jetson, edge AI | Running models on the robot | 🟡 |
| Isaac Sim and Isaac Lab | Simulate robots; train policies with thousands in parallel | 🔴 |
| RL in Isaac Lab 🆕 | PPO, reward design, reward hacking (AFS ch 16) | 🟡 |
| Domain randomisation 🆕 | Vary the sim so reality looks like one more variation | 🟡 |
| Sim-to-real, both ways 🆕 | Randomisation and system ID one way; scanning and live state sync the other (AFS ch 21) | 🟡→🔴 |
| Robot foundation models 🆕 | VLAs that see, read and act: GR00T, Skild Brain, π (AFS ch 20) | 🟢→🟡 |
| LLM agents driving robots 🆕 | RoboClaw, ROSClaw (OpenClaw ↔ ROS 2) | 🟢→🟡 |
| Robot safety: Halos 🆕 | IGX Thor, Halos OS, certification lab (IEC 61508 / ISO 13849) (AFS ch 23) | 🟢 |
| Mixed reality 🆕 | Headsets to teleoperate robots and record demos | 🟢 |
| Companies 🆕 | Skild AI, Figure, Agility, Boston Dynamics, idealworks: who hires for what | 🟢 |

- 🟢 Sensors, actuators, joints, the sense–think–act loop; what a VLA is
- 🟡 Isaac Sim Python script; a policy trained in Isaac Lab; my robot build on ROS 2
- 🔴 Sim-to-real: train in sim, run on a real robot, measure and explain the gap

### T8 — Industrial integration and operations ⭐⭐

**In one line:** connecting twins to the real factory: machines, data, plans and decisions.
**Why for me:** this is where I become an **architect**, not just a user. Clients pay for this.
**Needs:** T2, T5 → **leads to:** T11. **Read:** AFS ch 17, 18, 22, 23.

| Topic | In one line | Aim |
|---|---|---|
| Industrial software map 🆕 | CAD, CAE, PLM/PDM, ERP, MES, SCADA, EDA: who uses each | 🟢 |
| ISA-95 pyramid | Levels from sensors up to business systems | 🟢 |
| WMS → WCS → FMS 🆕 | Warehouse management → control → fleet management | 🟡 |
| AMR fleets, intralogistics 🆕 | Many robots moving goods inside a site | 🟡 |
| PLC basics | IEC 61131-3; ladder and structured text | 🟢→🟡 |
| OPC UA and MQTT | The two main ways machines share data | 🟡 |
| Kepware | Reads PLC data and serves it over OPC UA / MQTT | 🟢 |
| Sim ↔ PLC 🆕 | Map scene joints to PLC tags; a real controller drives the virtual machine | 🟡 |
| Virtual commissioning | Test the control logic on the twin before the real line exists | 🟡 |
| FAT / SAT 🆕 | Factory and site acceptance tests; commissioning documents | 🟢 |
| IoT ↔ twin live link 🆕 | Stream live state; the twin starts from now and predicts ahead | 🟡 |
| Kafka, time-series DBs 🆕 | Moving and storing streams of machine data | 🟡 |
| cuOpt 🆕 | GPU solver for routing and scheduling (AFS ch 17) | 🟡 |
| Camera inspection agents 🆕 | TAO (train) + DeepStream (run) + Metropolis VSS with Cosmos Reason (ask the video) (AFS ch 22) | 🟡 |
| Factory planning 🆕 | Layout, flow and robot reach tested in a twin before building (AFS ch 23) | 🔴 |
| FOX blueprint 🆕 | NVIDIA's factory-operations agent on NemoClaw + Nemotron with operational twins (AFS ch 23) | 🟡 |
| Asset Administration Shell | A standard digital "passport" for each machine | 🟢 |
| Reusable architecture patterns | The same reference design reused across sites | 🔴 |

- 🟢 What MES, SCADA, PLM and DES each do; the ISA-95 pyramid
- 🟡 A simulated PLC → OPC UA → MQTT → a prim moving in Omniverse
- 🔴 A reusable reference architecture for a live factory twin with prediction and an operations agent

### T9 — Accelerated computing ⭐

**In one line:** making the GPU do the work: CUDA, the library shelf on top of it, and Warp for Python.
**Needs:** T1, T2 → **leads to:** T10, T6 (Warp), T3 (training speed). **Read:** AFS ch 24.

| Topic | In one line | Aim |
|---|---|---|
| Parallel computing | Same small job on lots of data at once | 🟢 |
| CUDA | Threads, blocks, grids; GPU memory | 🟢→🟡 |
| CUDA-X 🆕 | Ready-made GPU libraries: cuBLAS, cuDNN, cuDF, cuOpt, RAPIDS, TensorRT | 🟢→🟡 |
| Warp 🆕 | Python functions marked `@wp.kernel` run on the GPU; differentiable | 🟡 |
| Unified memory, DGX Spark | CPU and GPU share one pool of memory | 🟢 |
| Model serving 🆕 | TensorRT, Triton, NIM, vLLM, TensorRT-LLM: making inference fast | 🟢→🟡 |
| Profiling | Nsight: where the time really goes | 🟡 |

- 🟢 Serial vs parallel; threads, blocks, grids; why CPU ↔ GPU copies cost time
- 🟡 A Warp kernel (point-cloud cleanup or a physics test); profile it with Nsight
- 🔴 Speed up a real workload and explain the before/after numbers

### T10 — Data centre and AI infrastructure ○→⭐

**In one line:** how many GPUs become one big computer, and how it's kept safe and running.
**Needs:** T9 → **leads to:** T11.

| Topic | In one line | Aim |
|---|---|---|
| Why one GPU isn't enough | Models and scenes bigger than one card | 🟢 |
| NVLink, NVSwitch | Fast links between GPUs in one server | 🟢 |
| InfiniBand, Ethernet, spine-leaf | Networks between servers | 🟢 |
| PCIe, CXL | Links inside a server | 🟢 |
| BlueField DPUs, DOCA 🆕 | Network cards with their own computer for security and data jobs | 🟢 |
| NVIDIA Sentry 🆕 | Watches agents from the DPU and can quarantine rogue ones (AFS ch 14) | 🟢 |
| Storage, power, cooling | What limits a real AI data centre | 🟢 |
| OVX, DGX | NVIDIA's servers for Omniverse and AI | 🟢 |
| Cloud (Azure, AWS, GCP) | Renting all of this by the hour | 🟢→🟡 |
| Reliability, observability | Knowing when something is wrong before users do | 🟢 |

- 🟢 What each link (PCIe, NVLink, InfiniBand) connects
- 🟡 Draw a DGX/OVX cluster: GPUs, switches, storage, network
- 🔴 Size infrastructure for an enterprise Omniverse + AI deployment

### T11 — Architecture, safety and showing my work ⭐

**In one line:** designing whole systems, keeping them safe, and proving I can.
**Needs:** most of the above.

| Topic | In one line | Aim |
|---|---|---|
| What an architect does | Decides the parts, the links and the trade-offs, then writes them down | 🟢 |
| C4 and UML diagrams | Standard ways to draw systems | 🟡 |
| Solution design documents | Problem, options, choice, risks, cost | 🟡 |
| Four-pillar twin, closed-loop intelligence 🆕 | Twin = model + data + analytics + action; it senses, predicts and acts back | 🟡 |
| MBSE 🆕 | Model-based systems engineering: the design lives in models, not documents | 🟢 |
| Scan-to-model 🆕 | Real site → scan → twin, as a service | 🟡 |
| Functional safety 🆕 | IEC 61508, ISO 13849, ISO 26262; FMEA (what can fail and how bad) | 🟢 |
| AI security and governance | Evals, guardrails, sandboxing, approved models | 🟡 |
| Cost estimation | Hardware, licences, cloud, people | 🟡 |
| Showing the work 🆕 | Public reference code, tutorials, blog posts, workshop papers (ICRA, IROS, CoRL), a portfolio | 🟡 |
| Technical writing, video | My YouTube series and docs | 🟡 |
| Certifications | NVIDIA DLI and OpenUSD certs → cloud fundamentals → cloud architect → TOGAF | 🟡 |
| Industry map, careers 🆕 | Who builds what; roles like Omniverse Solutions Architect, Digital Twin Engineer, Industrial AI Solutions Engineer, DevRel (OpenUSD) | 🟢 |

- 🟢 Architect vs developer; a C4 diagram of my robot build
- 🟡 A solution design doc for a realistic factory twin
- 🔴 Lead a design review; certifications in place; a public portfolio people cite

### T12 — Chip design ○

**In one line:** how chips are designed, from logic to silicon.
**Why:** general knowledge; it explains why GPUs are built the way they are. Lowest priority for my role.

| Topic | In one line | Aim |
|---|---|---|
| CMOS, VLSI flow | Spec → RTL → synthesis → layout → fab | 🟢 |
| Verilog | A language that describes hardware | 🟢 |
| ASIC / SoC architecture | Many blocks (CPU, GPU, AI) on one chip | 🟢 |
| AI-enabled chip design | AI tools placing and checking designs | 🟢 |
| Formal methods 🆕 | Ada/SPARK, TLA+: proving software or hardware is correct | 🟢 |

- 🟢 Transistor → gate → adder → CPU; the steps of a chip flow
- 🟡 A small Verilog module, simulated
- 🔴 Explain how AI tools now help design chips

---

## 4. The route: what to learn first

Python and the daily LeetCode/HackerRank stay first. Map lessons never replace them. Inside the map, this order fits my sprint:

| Step | Learn | Tracks | Proof |
|---|---|---|---|
| 1 | Lesson 1; working with AI every day (tokens, context, model choice) | T1, T4 | Explain-back + AFS Part 8 quiz |
| 2 | USD in Python: units, instancing, LODs, batch checks | T5 | A script that reports problems in a folder of USD files |
| 3 | Blender bpy batch jobs; CLI tools | T2, T5 | A batch add-on with a polycount report |
| 4 | Physics in practice: colliders, conveyors, callbacks | T6 | A clean conveyor scene with pushers |
| 5 | ML basics → PyTorch → RL in Isaac Lab | T3, T7 | A trained reach policy |
| 6 | Local AI, agents and safety (MCP, OpenShell, autonomy) | T4 | A 2-tool agent with an eval |
| 7 | Cosmos + Replicator + real-to-sim (NuRec) | T5, T7 | A synthetic dataset from my scene |
| 8 | OPC UA / MQTT live link; decision models; cuOpt | T8 | A twin that starts from live data and predicts ahead |
| 9 | Inspection agents; FOX and Halos as the "put it together" study | T8, T7 | A design doc |
| 10 | Warp / CUDA-X; simulation science | T9, T6 | A Warp kernel |
| 11 | Architecture, safety, portfolio | T11 | A design review and a public repo |

---

## 5. Pace

**My own pace.** No dates. Go down the route in order; one map lesson a week is plenty next to daily Python.

---

## 6. Lesson 1 (T1 🟢): What's inside a computer?

### The kitchen picture
Think of a computer as a **restaurant kitchen**:

| Part | Kitchen | What it really does |
|---|---|---|
| **CPU** | A few **master chefs** | A few very smart, very fast cores (e.g. 8–24). Great at tricky step-by-step jobs: running the OS, game logic, Python |
| **GPU** | **Thousands of helpers** | Thousands of simple cores (an RTX 4090 has 16,384). Each is slow alone, but together they chop 16,000 onions at once. Great for the *same small job on lots of data*: pixels, physics, AI maths |
| **RAM** | The **worktable** | Fast, temporary space for what the CPU is using now. Cleared when power goes off |
| **VRAM** | The **helpers' own table** | The GPU's own memory (24 GB on a 4090). A big USD scene or an LLM must **fit here** to run fast |
| **Storage (SSD)** | The **pantry** | Keeps everything permanently, but slower to fetch from |
| **PCIe** | The **corridor** between tables | Moves data between CPU/RAM and the GPU. Narrow compared with the tables themselves |

**Key idea:** speed often depends **not on how fast the cooks are**, but on **how fast ingredients reach them**. Moving data is usually the bottleneck. You will see this again in NVLink, unified memory and LLM inference.

### TPU, XPU, NPU
- **TPU** (Google): a chip built *only* for neural-network maths. Faster for that one job, useless for graphics.
- **NPU**: a small AI chip inside laptops/phones.
- **XPU**: a loose word for "any processing unit" (CPU, GPU, TPU…). Intel also uses it for its GPU line.
- The rule: **the more specialised the chip, the faster it is at its one job, and the less it can do anything else.**

### Unified memory (DGX Spark)
Normally the CPU and GPU have **separate tables** (RAM and VRAM) and data walks down the PCIe corridor. On **DGX Spark** (and Apple M-series), they **share one big table** (128 GB on Spark). No copying, and models too big for a 24 GB card can still run. Trade-off: that shared memory is slower than the top GPUs' own VRAM.

### Bits and logic gates (one paragraph)
Everything above is built from **transistors**: tiny switches that are on (1) or off (0). Wire a few switches together and you get a **logic gate**: AND (both on → on), OR (either on → on), NOT (flip it). Combine gates into adders, adders into a CPU. Billions of these switches make one chip. That is what **CMOS** and **VLSI** are about (T12).

### Explain-back questions (answer in your own words)
1. Why is a GPU faster than a CPU for rendering, but not for running Windows?
2. Your Isaac Sim scene is 30 GB and your GPU has 24 GB VRAM. What happens, and why?
3. What does "unified memory" change, and what does it cost?
4. In one sentence: what is a TPU, and why can't it render your scene?
5. Why is "moving data" often the real bottleneck?

---

## 7. Progress

| Track | 🟢 | 🟡 | 🔴 | Notes |
|---|---|---|---|---|
| T1 Computers | ⏳ Lesson 1 | | | |
| T2 Software | (Python ongoing) | | | |
| T3 AI/ML | | | | |
| T4 LLMs, agents & working with AI | | | | |
| T5 OpenUSD, Omniverse & pipeline | (user-level ✅) | | | coding side to learn |
| T6 Physics & sim | | | | |
| T7 Robotics | (hands-on ✅) | | | coding side to learn |
| T8 Industrial | | | | |
| T9 GPU computing | | | | |
| T10 Data centre | | | | |
| T11 Architecture, safety & portfolio | | | | |
| T12 Chip design | | | | |
