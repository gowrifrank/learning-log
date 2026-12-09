# Tech Map: From Basics to Hero

> A living document. It groups ~100 topics into **12 tracks**, puts them in an order where each one builds on the last, and shows how they connect.
> We rewrite it as we learn: each finished lesson gets ticked ✅ and its notes go into the track.
> Started: 30 Nov 2026 · Version 4 (9 Dec: 🆕 2026 in-depth topics in §3b; v2 topics from my own sources in plain words in §3c; the ground-up book is [AI From Scratch](ai-from-scratch.md), with Part 8 on working with AI every day)

---

## 0. How to use this map

- **Python stays the daily habit.** This map runs *alongside* it, **at our own pace**: no deadlines. Do one lesson at a time, from top to bottom.
- Items marked **➕** were added because they were missing from the original list but are needed to connect the rest.
- Items marked **🆕** were added on 9 Dec 2026 from our research into what NVIDIA and the robotics field shipped in 2026. Each has a row in §3b.
- Each track has three levels:
  - 🟢 **Basics**: you can explain it to a friend.
  - 🟡 **Working**: you can use it in a project.
  - 🔴 **Hero**: you can design with it and teach it on camera.
- **⭐ = core to your job** (Omniverse / Isaac Sim / digital twin / solutions architect). **○ = general knowledge**: learn the basics, go deep only if you need it.
- After every lesson, answer the **explain-back questions** in your own words. If you can't, read the lesson again.

---

## 1. The big picture: how everything connects

Almost every topic on the list sits somewhere on this stack. You **use** the higher layers in your job. Knowing the lower layers is what lets you design whole systems: that is what makes someone an architect.

```
 ┌───────────────────────────────────────────────────────────────┐
 │ 9  INDUSTRY SOLUTIONS   Industrial digitalization · virtual   │
 │    commissioning · MES/SCADA/PLM/IoT integration · end-to-end │
 │    solution architecture                                      │
 ├───────────────────────────────────────────────────────────────┤
 │ 8  PHYSICAL AI          Robotics · Isaac Sim / Isaac Lab ·    │
 │    robot joints · "automation → autonomy"                     │
 ├───────────────────────────────────────────────────────────────┤
 │ 7  SIMULATION & 3D      OpenUSD · Omniverse Kit · RTX ·       │
 │    PhysX · Newton · Warp · point clouds · MATLAB/COMSOL       │
 ├───────────────────────────────────────────────────────────────┤
 │ 6  AI APPLICATIONS      LLMs · prompting · RAG · agents ·     │
 │    LangChain/LangGraph · MCP · chatbots                       │
 ├───────────────────────────────────────────────────────────────┤
 │ 5  AI / ML MODELS       ML → deep learning → NLP · GenAI ·    │
 │    multimodal · training · inference                          │
 ├───────────────────────────────────────────────────────────────┤
 │ 4  SOFTWARE             Python · C/C++ · APIs · FastAPI ·     │
 │    microservices · system design · SDLC/Agile                 │
 ├───────────────────────────────────────────────────────────────┤
 │ 3  ACCELERATED COMPUTE  Parallel computing · CUDA · GPU       │
 │    profiling · unified memory (DGX Spark)                     │
 ├───────────────────────────────────────────────────────────────┤
 │ 2  DATA CENTRE & FABRIC NVLink / NVSwitch · InfiniBand ·      │
 │    Ethernet · PCIe · CXL · spine-leaf · distributed AI        │
 ├───────────────────────────────────────────────────────────────┤
 │ 1  HARDWARE             Digital electronics · CMOS · computer │
 │    architecture · CPU/GPU/TPU/XPU · VLSI · Verilog · ASIC/SoC │
 └───────────────────────────────────────────────────────────────┘
```

**Five threads that run through many layers** (look for these — they are the "aha" links):

| Thread | Where it shows up |
|---|---|
| **Parallelism** (do many things at once) | GPU cores (1) → NVLink between GPUs (2) → CUDA (3) → training big models (5) → thousands of robots training at once in Isaac Lab (8) → Warp/Newton physics (7) |
| **Data movement is the bottleneck** | RAM vs cache (1) → PCIe/NVLink speed (2) → unified memory on DGX Spark (3) → inference speed of LLMs (5) → streaming a live twin (9) |
| **Simulation makes AI** | Omniverse/Isaac make synthetic data and practice worlds (7, 8) → that data trains models (5) → models run back in robots (8) |
| **APIs glue everything** | REST/FastAPI (4) → MCP lets an LLM call tools (6) → Kit extensions talk to MES/SCADA (9) |
| **AI is now designing chips** | VLSI (1) ← AI-enabled design tools (5, 6) |

---

## 2. Cleaning up the list

Some items were duplicates or need a note:

| On your list | What it really is |
|---|---|
| Generative AI / Gen AI · AI Agent / Agentic AI / AI & Agentic Systems · Point Cloud / Pointcloud · Parallel Computing (×2) · Artificial Intelligence (×2) | Same topic, merged |
| **Nvidia SLI** | Old way to join 2 gaming GPUs. **Discontinued** — replaced by NVLink. Learn it only as history (1 paragraph). |
| **Nvidia Spark** | **DGX Spark**: a small desktop AI computer where the CPU and GPU **share one pool of memory** ("unified memory") |
| **Kepwire** | **Kepware (KEPServerEX)**: software that reads data from PLCs/machines and serves it over **OPC UA** / MQTT |
| **Cuopt Otnxt** | **NVIDIA cuOpt**: GPU-accelerated optimiser for routes, schedules and dispatch (vehicle routing, pick paths) |
| **Idleworks** | **idealworks**: BMW-founded maker of the iw.hub AMR and the AnyFleet fleet manager; used in Omniverse/Isaac factory demos |
| **Newton** | Open-source physics engine for robotics (NVIDIA + Google DeepMind + Disney), built on **Warp** |
| Claude Code / OpenAI / GenAI **project structure** | How to lay out folders, configs and prompts in an AI repo |

---

## 3. The 12 tracks, in learning order

Order rule: **foundations first, then whatever your job uses daily, then depth.**

| # | Track | Type | Needs first |
|---|---|---|---|
| T1 | How computers work | ○→⭐ | nothing |
| T2 | Software foundations (beyond Python) | ⭐ | T1, your Python |
| T3 | AI / ML foundations | ⭐ | T2 |
| T4 | LLMs, prompting, RAG, agents | ⭐ | T3 |
| T5 | OpenUSD & Omniverse platform | ⭐⭐ | T2 |
| T6 | Physics & simulation | ⭐ | T5 |
| T7 | Robotics & Physical AI | ⭐⭐ | T3, T6 |
| T8 | Industrial integration | ⭐⭐ | T2, T5 |
| T9 | Accelerated computing (GPU, CUDA) | ⭐ | T1, T2 |
| T10 | Data centre & AI infrastructure | ○→⭐ | T9 |
| T11 | Architecture & certifications | ⭐ | most of the above |
| T12 | Chip design (VLSI, Verilog) | ○ | T1 |

---

### T1 — How computers work ○→⭐
**Topics:** digital electronics, CMOS, C programming (basics), computer architecture, CPU vs GPU vs TPU vs XPU, RAM/VRAM, storage.
**Why for you:** you pick GPUs, size RAM for big USD stages and explain "why is this scene slow?". Every hardware conversation starts here.
**Links:** → T9 (GPU programming), T10 (data centres), T12 (chip design).
- 🟢 Bits, logic gates, what the CPU, GPU, RAM and VRAM each do. **← Lesson 1 below**
- 🟡 Cache, memory bandwidth, why the GPU is fast for some jobs and slow for others; a little C
- 🔴 Read a GPU spec sheet and predict where a workload will bottleneck

### T2 — Software foundations ⭐
**Topics:** ➕ Linux & terminal, networking basics (IP, ports, HTTP, TCP/UDP), Docker & Kubernetes, databases (SQL, time-series, vector DBs), Python (ongoing), DSA with Python (your LeetCode work), C++, REST API, FastAPI, microservices, system design, distributed systems, SDLC & Agile, project structure, Copilot/Cursor/Claude Code.
**Why for you:** Kit extensions are Python; real integrations are APIs and services.
**Links:** → T4 (agents are code), T5 (Kit), T8 (integration = APIs).
- 🟢 What an API is; client/server; HTTP GET/POST; JSON (you already know JSON!)
- 🟡 Build a small FastAPI service; split an app into 2 services
- 🔴 Design a system on a whiteboard: services, data, scaling, failure handling

### T3 — AI / ML foundations ⭐
**Topics:** ➕ maths for AI (vectors, matrices, probability, gradients), ➕ computer vision, ➕ reinforcement learning, ➕ MLOps, AI vs ML vs DL, data science, NumPy, pandas, machine learning, deep neural networks, NLP, multimodal, advanced model training, running models locally, 🆕 decision models (predictive → prescriptive), 🆕 data streaming & time-series prediction (anomaly detection, forecasting).
> 📗 Start here: **AI From Scratch** ([ai-from-scratch.md](ai-from-scratch.md), `AI-From-Scratch.pdf`), Parts 1–2 and 5.
**Why for you:** synthetic data from Omniverse is used to train these models; you need to speak the language.
**Links:** ← T2 (Python), T9 (GPUs train them) → T4, T7.
- 🟢 AI ⊃ ML ⊃ Deep Learning; training vs inference; what a "model" is
- 🟡 NumPy/pandas; train a small classifier; a tiny neural network in PyTorch
- 🔴 Fine-tune a model; explain overfitting, loss, evaluation on camera

### T4 — LLMs, prompting, RAG & agents ⭐
> 📘 Full detail: see the separate **AI Mastery** guide ([ai-mastery.md](ai-mastery.md), `AI-Mastery.pdf`).
**Topics:** ➕ embeddings & vector search, ➕ evaluation of LLM apps, ➕ fine-tuning (LoRA) and quantisation, Generative AI, LLMs, prompt engineering, RAG, chatbots, AI agents, agentic system design, functional agents, LangChain, LangGraph, MCP, GenAI/Claude/OpenAI project structure, 🆕 local AI (Ollama, quantisation, Nemotron, Qwen, gpt-oss), 🆕 coding agents (Claude Code, Codex, Antigravity), 🆕 open agent harnesses (Hermes Agent, OpenClaw), 🆕 agent sandboxes & safety (NVIDIA OpenShell, NemoClaw), 🆕 agent skills & memory.
**Why for you:** "talk to your factory twin" assistants are a hot Omniverse use case.
**Links:** ← T3 → T8 (agent that reads SCADA data), T5 (MCP server for Omniverse).
- 🟢 What an LLM does (predict next token), prompt, context, tokens; token cost, model choice, autonomy levels (AI From Scratch Part 8)
- 🟡 Build a RAG chatbot over your own notes; an agent with 2 tools; an MCP server
- 🔴 Design a multi-agent system with reliability, observability and security

### T5 — OpenUSD & the Omniverse platform ⭐⭐
**Topics:** ➕ 3D maths (transforms, matrices, quaternions), ➕ Omniverse Replicator (synthetic data), ➕ Omniverse Blueprints (e.g. Mega), ➕ Cosmos world foundation models, ➕ AOUSD standard, OpenUSD, USD Composer, Kit SDK, extensions, Nucleus, RTX rendering, Live Sync/Live Connect, end-to-end Omniverse pipeline, enterprise solutions on Omniverse, emerging NVIDIA tech, 🆕 Cosmos Predict / Transfer / Reason, 🆕 USD optimisation (instancing, payloads, LODs, scene budgets), 🆕 real-to-sim with Omniverse NuRec (3D Gaussian splatting).
**Why for you:** this is your home turf as a user. The gap is **coding it**.
**Links:** ← T2 → T6, T7, T8.
- 🟢 Stage, prim, attribute, layer, reference, payload (in plain words)
- 🟡 Write USD with Python `pxr`; build a Kit extension with a UI button
- 🔴 Design an enterprise pipeline: CAD → USD → Nucleus → live twin → users

### T6 — Physics & simulation ⭐
**Topics:** PhysX, Newton, NVIDIA Warp, 🆕 differentiable simulation (Warp), discrete-event simulation, MATLAB, Simulink, COMSOL.
**Why for you:** a twin is only as trustworthy as its physics.
**Links:** ← T5, T9 (Warp = Python that runs on the GPU) → T7.
- 🟢 Rigid body vs articulation vs soft body; time step; continuous vs discrete-event sim
- 🟡 Warp kernel in Python; MATLAB/Simulink model of a motor
- 🔴 Choose the right solver for a problem and explain the trade-off

### T7 — Robotics & Physical AI ⭐⭐
**Topics:** ➕ ROS 2, ➕ kinematics (forward/inverse), ➕ control (PID), ➕ SLAM & navigation, ➕ sensors (lidar, depth cameras), ➕ Jetson edge AI, ➕ Isaac ROS / GR00T (humanoids), robotics, Isaac Sim, Isaac Lab, next-generation robot joints (actuators), point clouds, point cloud → sim-ready asset pipeline, physical AI, automation → autonomy, real-world AI applications, 🆕 robot foundation models (GR00T, Skild Brain, π), 🆕 LLM agents driving robots (RoboClaw, ROSClaw), 🆕 sim-to-real **both ways** (domain randomisation ↔ real-to-sim), 🆕 robot safety (NVIDIA Halos for Robotics), 🆕 reinforcement learning in Isaac Lab (PPO, reward design).
**Why for you:** NVIDIA's biggest bet; your AMR/KUKA background fits perfectly.
**Links:** ← T3, T6 → T8.
- 🟢 Sensors, actuators, joints, the sense–think–act loop; what a point cloud is
- 🟡 Isaac Sim Python script; train a robot policy in Isaac Lab; clean a scan into a USD asset
- 🔴 Sim-to-real: train in sim, deploy on a real robot, explain the gap

### T8 — Industrial integration ⭐⭐
**Topics:** ➕ OPC UA & MQTT in depth, ➕ PLC basics (IEC 61131-3), ➕ Asset Administration Shell (AAS), ➕ Metropolis (video analytics for factories), integration between Omniverse, MES, SCADA, DES, PLM, robotics and IoT; Kepware; OPC UA; MQTT; virtual commissioning; cuOpt; industrial digitalization; reusable architecture patterns, 🆕 IoT ↔ twin live link (real-to-sim state sync), 🆕 Kafka & time-series databases, 🆕 camera inspection agents (TAO, DeepStream, Metropolis VSS + Cosmos Reason), 🆕 factory planning & operations agents (Mega, FOX blueprint).
**Why for you:** this is where you become an **architect**, not just a user. Clients pay for this.
**Links:** ← T2, T5 → T11.
- 🟢 What MES, SCADA, PLM, DES each do and who uses them; the ISA-95 pyramid
- 🟡 Data from a simulated PLC → Kepware/OPC UA → MQTT → a prim moving in Omniverse
- 🔴 Reusable reference architecture for "factory twin", with patterns you can reuse across clients

### T9 — Accelerated computing ⭐
**Topics:** ➕ TensorRT, Triton & NIM (fast model serving), parallel computing, CUDA, GPU & CPU work, GPU profiling (Nsight), unified memory, DGX Spark, accelerated computing platforms, inference & compute optimisation, 🆕 CUDA-X libraries (cuBLAS, cuDNN, cuDF, cuOpt, RAPIDS), 🆕 vLLM / TensorRT-LLM.
**Links:** ← T1 → T10, T6 (Warp), T3 (training speed).
- 🟢 Serial vs parallel; threads, blocks, grids; why copies between CPU and GPU cost time
- 🟡 First CUDA kernel (via Python first: Numba or Warp); profile with Nsight
- 🔴 Optimise a real workload and explain the before/after numbers

### T10 — Data centre & AI infrastructure ○→⭐
**Topics:** ➕ storage for AI, ➕ power & cooling, ➕ OVX servers (Omniverse), AI data centre, GPU fabrics, GPU-to-GPU communication, NVLink, NVSwitch, spine-leaf networks, InfiniBand, Ethernet, PCIe, CXL, distributed AI infrastructure, AI reliability & observability, cloud (Azure/AWS/GCP), 🆕 BlueField DPUs & DOCA, 🆕 NVIDIA Sentry (agent monitoring on DPUs).
**Links:** ← T9 → T11. (SLI lives here as history.)
- 🟢 Why one GPU isn't enough; what each link (PCIe, NVLink, InfiniBand) connects
- 🟡 Draw a DGX/OVX cluster: GPUs, switches, storage, network
- 🔴 Size infrastructure for an enterprise Omniverse + AI deployment

### T11 — Architecture & certifications ⭐
**Topics:** ➕ C4 & UML diagrams, ➕ communication & technical writing (your YouTube series), ➕ cost estimation, AI systems architecture, application architecture, solution design, end-to-end solutions architect, AI security & governance, 🆕 functional safety standards (IEC 61508, ISO 13849), 🆕 AI evals & guardrails, production AI engineering, TOGAF, cloud certs, NVIDIA DLI certificates, problem solving & aptitude.
- 🟢 What an architect does vs a developer; architecture diagrams (C4)
- 🟡 Write a solution design doc for a real-looking problem
- 🔴 TOGAF + one cloud cert + DLI certs; lead a design review
- **Suggested cert order:** DLI (OpenUSD / Omniverse / Isaac courses) → one cloud fundamentals (Azure AZ-900 or AWS Cloud Practitioner) → cloud architect cert → TOGAF

### T12 — Chip design ○
**Topics:** VLSI, VLSI flows, CMOS, Verilog, ASIC/SoC architecture for CPU/GPU/XPU, chip design from scratch, AI-enabled VLSI design.
**Why:** general knowledge; helps you understand why GPUs are built the way they are. Lowest priority for your role.
- 🟢 Transistor → gate → adder → CPU; the steps of a chip flow (spec → RTL → synthesis → layout → fab)
- 🟡 Write a small Verilog module and simulate it
- 🔴 Explain how AI tools now help design chips

---

## 3b. 2026 update: in-depth topics 🆕

> Added 9 Dec 2026 from our research. Facts about products change fast: check versions before you use them (verify).
> **Level** uses the same 🟢 basics / 🟡 hands-on / 🔴 expert ladder. "Aim" = how far I need to go for a Robotics & Physical AI role.
> Plain-words explanations of every row: **AI From Scratch**, chapter in brackets.

| Topic | Track | What it is (one line) | Why it matters for me | Aim |
|---|---|---|---|---|
| **Local AI** | T4 | Open-weight models on my RTX 4090 with Ollama; 4-bit quantisation fits ~30B models in 24 GB [ch 11] | Private, free experiments; agents over my own files | 🟡 |
| **Nemotron** | T4 | NVIDIA's open model family (Nano/Super/Ultra), MoE, built for agents and tool use [ch 8, 11] | The default brain in NVIDIA blueprints | 🟢→🟡 |
| **Claude Code / Codex / Antigravity** | T4 | Coding agents from Anthropic, OpenAI and Google: read the repo, edit, run, test [ch 13] | How I'll write Python, Kit and Isaac code faster | 🟡 |
| **Hermes Agent** | T4 | Nous Research's open (MIT) agent with persistent memory and self-improving skills [ch 13] | Shows how agents learn new skills; runs inside NemoClaw | 🟢 |
| **OpenClaw / "claws"** | T4 | Open agent runtime linking models to tools and chat apps [ch 13] | The harness under NemoClaw and ROSClaw | 🟢 |
| **OpenShell** | T4/T11 | NVIDIA's open (Apache 2.0) sandbox runtime controlling an agent's files, network, credentials and tools [ch 14] | The safe way to let agents touch real systems | 🟢→🟡 |
| **NemoClaw** | T4 | NVIDIA blueprint = model (Nemotron) + harness (OpenClaw / Hermes / Deep Agents) + OpenShell [ch 14] | Base of FOX and enterprise agents (Siemens, Cadence) | 🟡 |
| **Agentic AI & AI agents** | T4 | Models in a think → act → observe loop with tools, memory, MCP [ch 12] | My Job Agent; "talk to your twin" assistants | 🟡→🔴 |
| **NVIDIA Sentry + DOCA** | T10 | Agent watchdog on BlueField-4 DPUs, built on DOCA; quarantines rogue agents from outside the host [ch 14] | Data-centre security language for architect roles | 🟢 |
| **Cosmos** | T5/T7 | World foundation models: Predict (future video), Transfer (sim → photoreal variations), Reason (physical VLM) [ch 19] | Synthetic data at scale from my Omniverse scenes | 🟡 |
| **Real-to-sim (NuRec, 3DGS)** | T5/T7 | Camera captures → Gaussian splats → OpenUSD scenes Isaac Sim can render [ch 21] | Bridges my scan-to-USD skill to neural reconstruction | 🟡 |
| **Sim-to-real, both ways** | T7 | Domain randomisation, system ID and noise models one way; scanning and live state sync the other [ch 21] | The core Physical AI skill interviewers probe | 🟡→🔴 |
| **USD optimisation skills** | T5 | Instancing, payloads, LODs, triangle and material budgets, clean hierarchies, validators [ch 21] | My edge: huge factory scenes that run in real time | 🔴 |
| **IoT ↔ real-to-sim connection** | T8 | OPC UA / MQTT → stream → twin starts from the live state and predicts ahead [ch 18] | Live operational twins (what FOX shows) | 🟡 |
| **Data streaming & prediction** | T3/T8 | Kafka, time-series DBs, anomaly detection, forecasting, predictive maintenance [ch 18] | Turns a twin from a 3D picture into a decision tool | 🟡 |
| **Decision models** | T3/T8 | Descriptive → predictive → prescriptive; forecast → optimise → test in twin → act [ch 17] | How twins earn money for clients | 🟡 |
| **cuOpt** | T8/T9 | NVIDIA's open GPU solver for routing and LP/MILP [ch 17] | AMR and port fleet planning | 🟡 |
| **Reinforcement learning** | T3/T7 | Learn a policy from reward by trial and error; PPO in Isaac Lab [ch 16] | Robot skills; RL Gym hackathon | 🟡 |
| **Robot foundation models** | T7 | VLAs that see, read and act: GR00T, Skild Brain, π [ch 20] | Where robotics hiring is heading | 🟢→🟡 |
| **Skild AI** | T7 | Robot-brain company: "omni-bodied" Skild Brain; $14B+ valuation (Jan 2026); ABB/UR partners; bought Fetch [ch 20] | Possible employer; shows the market | 🟢 |
| **RoboClaw / ROSClaw** | T7 | LLM agents that drive robots: one VLM controller for data, learning and execution / OpenClaw ↔ ROS 2 [ch 20] | Agents meet robots: a portfolio project idea | 🟢→🟡 |
| **Camera-based inspection agents** | T8 | TAO (train) + DeepStream (run) + Metropolis VSS with Cosmos Reason (ask the video) [ch 22] | Twin-first inspection systems for clients | 🟡 |
| **Factory planning** | T5/T8 | Layout, flow and robot reach tested in a twin before building; Mega for robot fleets [ch 23] | My daily work, now with AI on top | 🔴 |
| **FOX blueprint** | T8 | NVIDIA Factory Operations blueprint: an autonomous factory-manager agent on NemoClaw + AI-Q + Nemotron with Omniverse operational twins (June 2026) [ch 23] | The exact job I want to do, as a product | 🟡 |
| **NVIDIA Halos for Robotics** | T7/T11 | Full-stack robot safety: IGX Thor, Holoscan Sensor Bridge, Halos OS, certification lab (IEC 61508 / ISO 13849) [ch 23] | Safety language for industrial robot roles | 🟢 |
| **CUDA-X** | T9 | NVIDIA's shelf of GPU libraries on CUDA: cuBLAS, cuDNN, cuDF, cuOpt, TensorRT, DOCA… [ch 24] | Know what to reach for before writing kernels | 🟢→🟡 |
| **Warp** | T6/T9 | Python GPU kernels (`@wp.kernel`), differentiable; Newton physics is built on it [ch 24] | The realistic path to GPU coding for me | 🟡 |
| **Copperclad** | ? | Not found in our research: spelling to confirm with Gowri | | |

**Order to learn them (fits the sprint):** local AI → agents & safety (OpenShell, NemoClaw) → RL in Isaac Lab → Cosmos + real-to-sim → IoT live link + decision models + cuOpt → inspection agents → FOX / Halos as the "putting it together" study → Warp / CUDA-X.

---

## 3c. v2 topics from my own sources, in plain words 🆕

> Added 9 Dec 2026: every topic from [Topics From My Own Sources](tech-topics-from-my-sources.md) §15–26, one plain line each, so each one has a "basics" explanation before it gets a lesson. General skills only.
> **Aim** uses the 🟢 basics / 🟡 hands-on / 🔴 expert ladder. ⭐ = my edge already (3D, USD, Isaac Sim): learn to *code* it, not just use it.
> AI topics from §23 are explained in full in **AI From Scratch Part 8** (chapters 25–30).

### CAD, meshes and materials (T5) ⭐

| Topic | In one line | Aim |
|---|---|---|
| CAD and scan formats | STEP and JT carry exact CAD shapes, NWD and DWG carry plant/building models, E57 carries laser scans; heavy because they keep every tiny detail | 🟡 |
| CAD → USD conversion | Importers turn CAD into USD meshes; batch scripts do hundreds of files the same way | 🔴 |
| Stage units and up-axis | USD stages declare metres-per-unit and Y-up or Z-up; a mismatch gives a 100× giant or a robot lying on its side | 🟡 |
| Very large files | Split by area, save checkpoints, make jobs resumable so one crash doesn't lose hours | 🟡 |
| 2D drawings → 3D | Read positions from a 2D layout and place 3D assets at those coordinates | 🟡 |
| Retopology | Rebuilding a mesh with fewer, cleaner faces; by hand or automatic; then judge it by eye | 🔴 |
| LODs | Several versions of one asset, from detailed to simple; the far-away ones swap in automatically | 🔴 |
| Triangle budgets | A limit on triangles per scene so it runs in real time; cut hidden and tiny details first | 🔴 |
| Simplify small parts | Replace bolts and tiny parts with boxes and cylinders | 🟡 |
| Repeated parts and instancing | Spot identical parts (by name or shape) and store one mesh used many times: less memory, faster scenes | 🔴 |
| Finding similar assets | Group look-alike assets automatically (shape matching or embeddings) | 🟡 |
| UV unwrapping | Flatten a 3D surface to 2D so a texture can be painted on it | 🟡 |
| PBR maps | Base colour, normal, roughness, metallic, AO: the images that make a material look real under any light | 🟡 |
| OmniPBR and MDL | Omniverse's material description; binding = attaching a material to a prim | 🔴 |
| Automated texturing | Scripts that apply material templates and bind textures without clicking | 🟡 |

### Scans and point clouds (T5, T7)

| Topic | In one line | Aim |
|---|---|---|
| Laser scanning basics | A scanner measures millions of 3D points; density = how close the points are | 🟡 |
| CloudCompare basics | Free tool to clean, slice and thin out point clouds | 🟡 |
| Surface reconstruction | Turning points into a mesh (e.g. Poisson, ball-pivoting); each trades smoothness against detail | 🟡 |
| Limits of scan data | Scans miss hidden surfaces, shiny and dark objects, and carry no part names or physics | 🟢 |

### Isaac Sim physics in practice (T6) ⭐

| Topic | In one line | Aim |
|---|---|---|
| Rigid bodies, colliders, joints | Bodies that move, shapes that touch, links that hold them; an articulation root makes a chain one robot | 🔴 |
| Centre of mass and bounds | Where the weight sits; local vs world bounding boxes; a moved pivot shifts both and breaks physics | 🔴 |
| Cloth vs scripted deformation | Real cloth sim is costly; a scripted bend often looks the same for less | 🟡 |
| Cables and ropes | A chain of small bodies joined end to end | 🟡 |
| Conveyors and pushers | Surface velocity moves parts along a belt; pushers are driven joints | 🔴 |
| Physics callbacks | Code that runs every physics step; unsubscribe old ones or they pile up | 🟡 |
| Safe scene scripts | Setup and teardown functions; read-only checks before changing anything | 🟡 |
| Debugging method | Fresh scene, find the cause first, change one thing at a time | 🟡 |

### Assets, tools and pipelines (T2, T5)

| Topic | In one line | Aim |
|---|---|---|
| Parametric assets | An object built from numbers (length, spacing, height), so one script makes every size | 🔴 |
| Modular kits | Repeating, tileable pieces plus end caps and options, snapped together | 🟡 |
| Measurements → rules | Turning real dimensions into parameters and limits | 🟡 |
| Blender Python (bpy) | Scripting Blender: add-ons (`bl_info`), operators (actions), panels (buttons in the side bar) | 🟡 |
| Blender batch jobs | Import many files, take screenshots, report polycounts, without clicking | 🟡 |
| Auto-renaming | Name parts from their position and job, by script | 🟢 |
| Reusable building blocks | Scripts, templates, presets and validators kept as a toolkit, not rewritten each time | 🟡 |
| Asset versioning | Keeping versions of assets so projects can reuse and roll back | 🟡 |
| SimReady specification | NVIDIA's rules for sim-ready assets: physics, semantic labels, articulation data | 🔴 |
| USD schemas | Defining my own prim types and attributes in USD | 🟡 |
| DCC plugins and Kit extensions | Add-ons for Blender, Maya, Substance; Omniverse extensions in Python (later C++) | 🔴 |
| Automated QA | Scripts that check assets and scenes against rules before anyone opens them | 🔴 |
| Performance monitor | A small panel showing GPU load and frame time inside the sim | 🟡 |

### Twins, integration and simulation science (T3, T6, T8, T11)

| Topic | In one line | Aim |
|---|---|---|
| Sim ↔ PLC over OPC UA | Map scene joints to PLC tags so a real controller drives the virtual machine | 🟡 |
| Scripts → tool | Wrap working scripts in a simple UI or web page so others can use them | 🟡 |
| Industrial software map | CAD (design), CAE (analysis), PLM/PDM (product data), ERP (business), MES (shop floor), SCADA (control), EDA (chips) | 🟢 |
| Docker and Kubernetes | Package an app with everything it needs (Docker); run many of them reliably (Kubernetes) | 🟡 |
| Lagrangian / multibody dynamics | The maths that turns a robot's joints and masses into equations of motion | 🟢→🟡 |
| Contact and friction models | How a simulator decides what happens when things touch and slide | 🟢 |
| FEM and deformables | Cut a soft object into small elements to compute how it bends | 🟢 |
| Numerical methods | Time-stepping, solvers, model reduction, linear algebra: how a sim computes the next frame | 🟢→🟡 |
| GPU programming (CUDA, Warp) | Code that runs thousands of small jobs at once on the GPU (AI From Scratch ch 24) | 🟡 |
| Co-simulation, SIL / HIL | Running a controller model (Simulink) or real controller hardware against the sim | 🟢→🟡 |
| Showing the work | Papers at robotics workshops, public reference code, tutorials, a portfolio | 🟡 |

### Python and setup (T1, T2)

| Topic | In one line | Aim |
|---|---|---|
| CLI tools | Python scripts with proper options (`argparse`, `click`) | 🟡 |
| Packaging | Turning code into an installable package (`pyproject.toml`) | 🟡 |
| Git workflows | Branches, pull requests and reviews for a team | 🟡 |
| Workstation setup | Pick a Linux for Isaac Sim, ROS 2, Blender and Docker; write the setup down so it can be rebuilt | 🟡 |
| Reading list | Automate the Boring Stuff; Fluent Python ch 1–8 | 🟢 |

**Order to learn them (fits daily Python + the sprint):** units, instancing and LODs (I already half-know these) → bpy batch jobs → USD Python for conversion checks → physics in practice → parametric assets → SimReady + automated QA → point clouds → OPC UA link → simulation science, a bit each month.

---

## 4. Pace

**Our own pace.** No dates. Go down the tracks in order; Python and the daily LeetCode/HackerRank stay first, and map lessons never replace them.

---

## 5. Lesson 1 (T1 🟢): What's inside a computer?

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

## 6. Progress

| Track | 🟢 | 🟡 | 🔴 | Notes |
|---|---|---|---|---|
| T1 Computers | ⏳ Lesson 1 | | | |
| T2 Software | (Python ongoing) | | | |
| T3 AI/ML | | | | |
| T4 LLMs & agents | | | | |
| T5 OpenUSD/Omniverse | (user-level ✅) | | | coding side to learn |
| T6 Physics & sim | | | | |
| T7 Robotics | (hands-on ✅) | | | coding side to learn |
| T8 Industrial | | | | |
| T9 GPU computing | | | | |
| T10 Data centre | | | | |
| T11 Architecture & certs | | | | |
| T12 Chip design | | | | |
