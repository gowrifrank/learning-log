# Topics From My Own Sources

> **Topics only, no lessons yet.** Every topic and subtopic I found in my own material, sorted into the tracks of the [Tech Map](tech-map.md) so I can add them to my basics PDF later.
> Started: 1 Dec 2026 · **Version 2 (9 Dec 2026): added sections 15–26 from my work documents and text notes** · own pace, no deadlines.

---

## 0. How to read this

**Where I looked** (tag shown after each topic):

| Tag | Source |
|---|---|
| `FY` | My FY Goals document (Oct 2026 → Feb 2027 goals) |
| `CV` | My resume (June 2026) and the robotics draft |
| `LI` | My LinkedIn profile |
| `SS` | Screenshots on my phone: LinkedIn posts I saved (Oct 2025 → Nov 2026), robotics clips |
| `JD` | Job posts I saved (NVIDIA, Apple, Google, defence labs and others) |
| `WD` | Skills I used in my 2026 work (general skill names only, v2) |
| `NT` | My own text notes: career skills list, "next in line" tool ideas, to-do lists, AI training plan (v2) |

**Marks:**
- ➕ = **not in the Tech Map yet**. Add it.
- No mark = already in the Tech Map (or part of a topic that is). This list shows where I actually met it.

**What I skipped on purpose:** games and level design, memes, finance, personal posts.

**How much I read:** my phone has about 16,000 screenshots. I read a spread of about 140 of them (the LinkedIn ones from 2026 gave the most), plus all four documents in full. So this list is a **strong first pass, not the full list**. See section 28.

---

## 1. Robot description and modelling (T7)

- ➕ **Robot description formats:** URDF, MJCF (MuJoCo), USD for robots `SS`
- ➕ **Common URDF mistakes:** zero or fake inertia · wrong joint axis · heavy mesh used for collision · wrong joint limits · centre of mass (COM) ignored `SS`
- ➕ **How to check a URDF:** test in a simulator (Gazebo, PyBullet) · check inertia and COM · check each joint axis · gravity and collision check · low-gain controller test `SS`
- **Joints, links, articulations** · degrees of freedom (a 7-DoF arm) · forward and inverse kinematics · kinematics import from CAD (NX, 3DExperience) `CV` `SS`
- ➕ **Mobile bases:** omni-wheels · holonomic motion · anisotropic friction · self-balancing robots · quadrupeds
- ➕ **Arms and grippers:** cobots · interchangeable end-effectors · vision-guided picking `SS`
- ➕ **Robot types to know:** AMR, AGV, reach-truck AMR, cobot, humanoid, quadruped, drone `SS` `CV`

## 2. Simulation engines and Sim2Real (T6, T7)

- **Physics engines:** PhysX `CV` · Newton `SS` · Warp `SS` · ➕ MuJoCo `SS` · ➕ Gazebo `SS` · ➕ PyBullet `SS`
- **Rigid-body dynamics:** joints, articulations, collision setup, friction `CV`
- ➕ **Sim2Real gap:** why robots oscillate or drift in real life · domain randomization · testing with low gains `SS`
- ➕ **Fluids and coating in simulation:** CFD (OpenFOAM, Ansys Fluids) · particle impacts with Warp · spray paint deposition · wet film thickness (WFT) `SS`
- ➕ **Weather in simulation:** snow simulated offline, replayed live in Isaac Sim `SS`
- ➕ **Software-in-the-loop (SIL) and hardware-in-the-loop (HIL):** run the real control software against the sim, then on real hardware (Jetson) `SS`
- **Simulation workflow:** simulate → generate data → validate in software → deploy to hardware `SS`
- **State-machine-driven cycle logic** in Isaac Sim `CV`

## 3. Robot learning and Physical AI models (T3, T7)

- **Reinforcement learning for walking:** Isaac Lab · ANYmal-C policy trained on a gaming GPU · Spot with RSL-RL · walking emerges from trial and error `SS`
- ➕ **Text-to-motion:** NVIDIA Kimodo · motion diffusion models trained on human motion · prompts like "a person carrying a heavy package" `SS`
- ➕ **Learning from human video:** NVIDIA Video-to-Data (V2D) challenge · human-object interaction · egocentric video · grounding motion in simulation `SS`
- ➕ **VLA models** (vision-language-action) · why open-loop benchmarks look better than factory deployment `SS`
- ➕ **Reasoning AI for self-driving:** chain-of-thought is too slow for real-time control · train with discrete tokens, drive with a fast flow-matching decoder (10 steps instead of 128) `SS`
- **Cosmos world models** next to Omniverse and Isaac Sim `SS`
- **Synthetic data and domain randomization** for perception models `SS`

## 4. Omniverse, Isaac Sim and OpenUSD platform (T5)

- **OpenUSD scene composition:** modular hierarchies · references · variants · payloads · workcell to full plant `CV` `LI`
- ➕ **USD variants for parametric assets** (a conveyor with variable length, width, height) `FY`
- ➕ **Omniverse Connectors** (bring data from other tools): Revit, AutoCAD, Rhino, SketchUp, Siemens NX, SolidWorks, Creo, CATIA, Blender, Maya, 3ds Max, Substance Painter, Unreal, Unity `SS`
- ➕ **CAD-to-USD converters** · electrical harness data connectors · simulation-result overlays (for example Simpack) `SS`
- **Custom Omniverse extensions** · browser-based interface that streams the Omniverse view `SS`
- ➕ **Kit-CAE** (engineering simulation inside Omniverse): volume rendering · colour maps and alpha points · streamlines and contours · airflow around a car `SS`
- ➕ **Script nodes and Python triggers** in Isaac Sim: tag boxes by colour · pusher-based sorting · bulk asset population from folders · RTX real-time rendering `SS`
- **Isaac Sim learning path:** build a first robot (joints, physics, sensors, ROS 2) · import URDFs and real assets · synthetic data · SIL · HIL on Jetson · ROS 2 `SS`
- **NVIDIA certification:** OpenUSD Development exam (NCP-OUSD) · Isaac for Accelerated Robotics workshop `FY`

## 5. Digital twin strategy and architecture (T5, T8, T11)

- ➕ **The four-pillar twin:** Design twin · Simulation twin · Configuration twin · Performance twin `SS`
- ➕ **Twin lifecycle:** development gates · feedback from simulation, manufacturing, calibration and field data · links to validation tools and PLM `SS`
- ➕ **Closed-loop intelligence:** observe → reason → simulate → evaluate → optimise → act `SS`
- ➕ **Agentic twin:** an AI agent reasons, Omniverse represents the world, OpenUSD connects the data, Isaac Sim simulates physics, MCP/APIs connect the tools `SS`
- ➕ **MBSE** (model-based systems engineering): requirements → specs → block diagram → interfaces → assembly steps `SS`
- ➕ **Scan-to-model:** LiDAR/SLAM scan → millions of points → separate measured objects → editable models for BIM, twin and simulation `SS`
- **Virtual commissioning:** test the control software on the twin before the machine exists `CV` `SS`
- ➕ **Twin that answers questions:** an AI assistant that reads the twin and the manuals and replies with sources (no separate knowledge base) `SS`
- ➕ **Twin tools I saw:** realvirtual (Unity-based) · Prevu3D (scan-based twin) `SS`

## 6. Factory and warehouse automation (T8)

- ➕ **Warehouse software chain:** WMS → WCS → fleet manager (FMS) → AMR · PLC handshake at the pick station `CV` `SS`
- ➕ **AMR fleet topics:** pallet move dispatch · put-away and pick · reach-truck AMR · fleet emulation against real control software `SS`
- ➕ **Material handling and intralogistics:** conveyors · pallet wrapping (stretch film, wrap cycle) · pusher sorters · cycle time, collision and throughput analysis `CV` `SS`
- ➕ **Commissioning vocabulary:** FAT · SAT · site trials · I/O lists · logic diagrams · software manuals · commissioning reports · version control and change logs `JD`
- ➕ **Industrial control basics from job posts:** servo systems · pneumatics · sensors · drive components · hardware-software interfacing · control logic tuning `JD`
- **Safety in the twin:** safety interlocks · fault scenarios · event-based logic `CV`
- **OPC UA, MQTT, MES, SCADA, PLM** (already in the map) `CV` `LI`

## 7. Asset pipeline and standards (T5)

*Topics from my FY Goals document, the daily work behind my CAD-to-twin pipeline.*

- ➕ **CAD to sim-ready:** import (Pixyz) → retopology → UV → PBR → OmniPBR → collision, physics, kinematics `FY` `CV`
- ➕ **"Sim-ready" definition and QA:** benchmarks · review log · rework log · first-pass acceptance `FY`
- ➕ **Polygon reduction:** polycount before and after, average and best case `FY` `CV`
- ➕ **Standards pack (SOP):** topology · UV · PBR · OmniPBR · naming · export · packaging · USD layout · pre-handoff QA checklist `FY`
- ➕ **Automation tools:** Blender batch validator (topology, UV, naming, export) · Pixyz rule-based presets · Isaac Sim material and physics mapper · USD packager and validator `FY`
- ➕ **Asset library:** folder layout · USD asset structure · metadata · versioning · contribution and QA rules · client IP rules for reuse `FY`
- ➕ **Parametric design:** configurable conveyor (length, width, height, roller pitch, legs) · safety-fence and enclosure layout generator · configurator demo `FY`
- ➕ **Measuring improvement:** baseline · stopwatch log (asset, stage, start, end, rework loops) · before/after tables · adherence audit `FY`
- **Team skills:** mentoring · design reviews · knowledge sessions · presales demos `FY`

## 8. 3D content, rendering and real-time (T5)

- ➕ **Modelling and textures:** hard-surface and organic modelling · UV unwrapping · texel density · texture baking · Substance Painter smart materials `CV`
- ➕ **Rendering:** RTX path tracing · DLAA and AI denoiser · Arnold, V-Ray, Corona, Redshift, Octane, Cycles `CV` `LI`
- ➕ **Real-time optimisation (Unreal, Unity):** GPU profiling · LODs · culling · instancing (ISM/HISM) · trim sheets `CV` `LI`
- ➕ **Tools list:** Blender, Maya, 3ds Max, Cinema 4D, Unreal Engine 5, Unity, DaVinci Resolve, After Effects `CV`

## 9. Perception and spatial AI (T3, T7)

- **Computer vision for robots:** vision-guided manipulation · vision maturity detection (ripe or not) · environment recognition `SS`
- ➕ **Vision libraries:** OpenCV `SS`
- ➕ **Motion planning for arms:** MoveIt 2 `SS`
- **ROS 2** with Gazebo for a vision-based arm `SS`
- **SLAM and navigation:** spatial perception · coordinate transforms · motion planning · control `SS`
- ➕ **LiDAR uses:** scanning factories and warehouses · targeting moving objects `SS`
- ➕ **Mixed reality with robots:** a Quest 3 game that interacts with a physical self-balancing robot · spatial tracking · safe operation around people `SS`

## 10. AI for engineering work (T4)

- ➕ **Prompt-based CAD:** engineering drawing → editable SolidWorks model · three workflows: by hand, by AI prompt, by pre-planned MCP steps `SS`
- ➕ **Local assistants:** a voice assistant with Ollama + Whisper for engineering Q&A `SS`
- ➕ **Physics-informed AI:** NVIDIA NeMo for automatic meshing `SS`
- ➕ **Automated data pipelines** (days of manual work down to minutes) `SS`
- ➕ **Memory needed to run a model:** parameters × precision (F32, F8, BF16) = VRAM · tools that estimate it from model files (Hugging Face, safetensors) `SS`
- **AI-assisted coding and debugging** `JD`

## 11. Software and APIs (T2)

- ➕ **Six API styles:** REST · SOAP · GraphQL · gRPC · WebSockets · Webhooks `SS`
- ➕ **Debugging and performance tools:** debuggers · profilers · system analyzers `JD`
- **Python for pipelines:** batch validation · Isaac Sim scripting · template-driven scenes `CV` `FY`

## 12. Embedded, safety and electronics (T1, T12)

*Mostly from job posts. This is the "hardware side" of robotics.*

- ➕ **Embedded systems:** real-time operating systems (QNX, RT Linux) · ARM v8 low-level software · C and Ada/SPARK `JD`
- ➕ **Proving software correct:** formal specification and verification · TLA+ `JD`
- ➕ **Safety and security analysis:** FMEA · DFA · threat modelling · ISO 26262 (road-vehicle functional safety) `JD`
- ➕ **Power and analog electronics:** switching converters · DC-DC (boost) · class-D amplifiers · charge pumps · gate drivers · LDO · current sensing · EMI `JD`
- ➕ **Chip design jobs:** silicon digital design · EDA tools · floorplan and layout reviews · chip-level simulation `JD`
- **Digital electronics and microprocessor circuits** `JD`

## 13. Industry map and careers (T11)

- ➕ **NVIDIA-backed robotics companies, by type:** humanoids · robot foundation models · autonomous trucking · warehouse robots · construction robots · farming robots · sidewalk delivery · robotic manufacturing · surgical and dental robots `SS`
- ➕ **Robotics in India:** industrial robots installed per year is rising (about 3,200 in 2020 to about 10,500 in 2025) · AMR and cobot makers · companies like Addverb, GreyOrange, KUKA, ABB, Fanuc, Yaskawa `SS`
- ➕ **"Automation to autonomy":** AMR fleet with a fleet manager and a digital twin · AI factory automation labs `SS` `LI`
- ➕ **Maritime and ports:** shipyards · marine and heavy industry skills · a new shipyard in Tamil Nadu (links to my port twin) `SS`
- **Job titles I keep seeing:** simulation engineer · robotics engineer · solutions architect (generative AI) · manufacturing design engineer (robotics) · defence robotics (autonomy, guidance and navigation, platform control) `JD`
- **Reading a robotics job post:** required skills vs "ways to stand out" `JD`

## 14. Maths behind all this (T3, T5)

- **Vectors:** dot product · normalising a vector · the angle between two vectors (cos θ) `SS`
- ➕ **Trigonometry on a real machine:** cos θ to set a taper angle on a lathe `SS`
- **Transforms:** coordinate frames · rotations · matrices `SS`

---

*Sections 15–26 were added in version 2: general skill names only, from my 2026 work (`WD`) and my own text notes (`NT`).*

## 15. CAD files and conversion (T5)

- ➕ **CAD and scan formats:** JT · STEP · NWD · DWG · E57: what each one stores and why they get so heavy `WD`
- ➕ **CAD to USD conversion:** importers and converters · converting many files in one batch `WD`
- ➕ **Stage units and up-axis:** metres and Z-up, and what breaks when they are wrong `WD`
- ➕ **Working with very large files:** splitting, checkpoints, resuming `WD`
- ➕ **2D drawings to 3D:** reading coordinates from 2D layouts to place assets `NT`

## 16. Mesh optimisation (T5)

- ➕ **Retopology:** what it is · manual vs automated · judging visual quality after reduction `WD`
- ➕ **LODs (levels of detail):** making LODs by hand and automatically `WD` `NT`
- ➕ **Triangle budgets** for large scenes: where the triangles go, what to cut first `WD`
- ➕ **Simplifying small parts** into basic shapes (cylinders, boxes) `WD`
- ➕ **Recognising repeated parts:** naming rules and shape matching `WD`
- ➕ **Instancing:** one mesh, many copies · keeping instances from Blender to USD · checking them visually `NT`
- ➕ **Finding similar assets** and grouping look-alikes automatically `NT`

## 17. Materials and textures (T5)

- ➕ **UV unwrapping** and adding UVs to USD meshes `WD`
- ➕ **PBR texture maps:** base colour, normal, roughness, metallic, ambient occlusion `WD`
- ➕ **OmniPBR and MDL** (Material Definition Language): binding materials to prims `WD` `NT`
- ➕ **Automating texturing:** scripting Substance Painter · auto-binding textures · material templates `NT`

## 18. Point clouds to meshes (T5, T7)

- ➕ **Laser scanning basics:** E57 files · point density · millions of points `WD`
- ➕ **CloudCompare basics:** cleaning, slicing, sub-sampling a point cloud `WD`
- ➕ **Surface reconstruction:** ways to turn points into a mesh, and their trade-offs `WD`
- ➕ **Limits of scan data:** what a scan can and cannot give you `WD`

## 19. Isaac Sim physics in practice (T6)

- ➕ **Rigid bodies, colliders and joints:** fixed joints · articulation roots · testing one assembly on its own `WD`
- ➕ **Centre of mass and bounding boxes:** local vs world bounds · why a moved pivot breaks physics `WD`
- ➕ **Cloth physics vs scripted deformation** `WD`
- ➕ **Cables and ropes** as chains of joints `WD`
- ➕ **Conveyors and pushers:** surface velocity · pusher motion · snapping parts together `WD` `NT`
- ➕ **Physics callbacks:** subscribing to the physics step, cleaning up old subscriptions `WD`
- ➕ **Scripting a scene safely:** setup and teardown · read-only checks before changing anything `WD`
- ➕ **Debugging method:** when stuck, start fresh, diagnose first, change one thing at a time `WD`
- ➕ **More to try:** human rigging · fluid simulation `NT`

## 20. Parametric assets (T5)

- ➕ **Parametric assets:** build an object from numbers (length, spacing, width, height) `WD` `NT`
- ➕ **Modular kits:** repeated pieces · tileable pieces · end caps · optional pieces `NT`
- ➕ **From measurements to rules:** turning real dimensions into parameters `NT`

## 21. Blender scripting (T2, T5)

- ➕ **Blender Python API (bpy):** add-on structure (`bl_info`) · operators · side-bar panels `WD`
- ➕ **Add-on ideas to practise:** automatic UV seams · box collision proxies · an offline asset browser `WD`
- ➕ **Batch jobs in Blender:** bulk import, screenshots, polycount and size report `NT`
- ➕ **Auto-renaming parts** by position and function `NT`

## 22. Pipeline tooling and standards (T2, T5)

- ➕ **Reusable building blocks:** scripts · templates · plugins · import presets · export utilities · validation scripts `NT`
- ➕ **Asset versioning** and reusing assets across projects `NT`
- ➕ **NVIDIA SimReady specification:** physics properties · semantic labels · articulation metadata `NT`
- ➕ **USD schema authoring:** defining your own schemas `NT`
- ➕ **Plugins for DCC tools** (Blender, Maya, Substance) and Omniverse **Kit SDK extensions** in Python and C++ `NT`
- ➕ **Automated QA** of assets and scenes `NT`
- ➕ **Performance monitoring UI** (GPU, frame time) inside a sim `NT`

## 23. AI for 3D and engineering work (T3, T4)

- ➕ **Local models vs cloud models:** when to run an LLM on your own machine `WD`
- ➕ **Learning from demonstrations:** recording human steps as training data (imitation learning) `NT`
- ➕ **Models that generate meshes:** direct prediction vs step-by-step (autoregressive) models like MeshGPT and PolyGen `NT`
- ➕ **Context engineering:** writing handoff notes so another AI or person can continue the work `WD`
- ➕ **Tokens and model choice:** what a token is, what costs tokens, which model for which job `WD`
- ➕ **Testing AI agents:** batch runs and checking results automatically `WD`
- ➕ **Agent frameworks:** MCP · LangGraph · agentic architectures `NT`
- ➕ **NVIDIA AI stack:** Replicator (synthetic data) · Cosmos world models · NeMo · PhysicsNeMo · cuOpt (optimisation) `NT`

## 24. Twin platforms and integration (T5, T8, T11)

- ➕ **Linking a sim to real controllers:** mapping joints in the scene to PLC tags over OPC UA `NT`
- ➕ **From scripts to a tool:** wrapping scripts in a simple UI or web app `WD` `NT`
- ➕ **Industrial software map:** CAE · CAD · PLM · PDM · ERP · MES · SCADA · EDA `NT`
- ➕ **Cloud native:** Docker · Kubernetes · full-stack app development `NT`

## 25. Simulation science, the "Masters" list (T3, T6)

*From my career notes: the deep skills simulation roles ask for.*

- ➕ **Classical mechanics:** Lagrangian dynamics · multibody dynamics `NT`
- ➕ **Contact and friction models** · writing custom behaviours `NT`
- ➕ **FEM and deformables** `NT`
- ➕ **Numerical methods:** numerical integration · solver design · model reduction · linear algebra `NT`
- ➕ **GPU programming:** CUDA · NVIDIA Warp kernels · contributing to Newton or PhysX open source `NT`
- ➕ **Controller co-simulation:** Simulink / Simscape with the sim · HIL / SIL · RL for robots in Isaac Lab `NT`
- ➕ **Showing the work:** workshop papers (ICRA, IROS, CoRL) · public GitHub reference code, tutorials, blog posts · a portfolio `NT`

## 26. Python and setup skills (T1, T2)

- ➕ **CLI tools** with argparse or click `NT`
- ➕ **Python packaging** (Real Python's packaging track) `NT`
- ➕ **Reading list:** Automate the Boring Stuff · Fluent Python chapters 1–8 `NT`
- ➕ **Git workflows** for a team `NT`
- ➕ **Workstation setup:** choosing a Linux distro for Isaac Sim, ROS 2, Blender and Docker · sizing hardware for big sims · documenting a setup so it can be rebuilt `WD`
- **Job titles from my notes:** Senior 3D Technical Artist · Omniverse Solutions Architect · Digital Twin Engineer · Industrial AI Solutions Engineer · Developer Relations (Omniverse / OpenUSD) `NT`

---

## 27. Add to the Tech Map (the ➕ topics, by track)

> ✅ 9 Dec 2026: every row below is now inside its track in the Tech Map (v5), with a one-line explanation; the AI rows are also AI From Scratch Part 8.

| Track | New topics to add |
|---|---|
| **T1 / T12** | RTOS, ARM v8, Ada/SPARK, TLA+, FMEA/DFA, ISO 26262, analog and power electronics |
| **T2** | API styles (SOAP, GraphQL, gRPC, WebSockets, Webhooks) · debuggers and profilers |
| **T3** | VLA models · text-to-motion · learning from human video · reasoning AI for driving · domain randomization |
| **T4** | prompt-based CAD · Ollama + Whisper · NeMo · VRAM estimation |
| **T5** | USD variants · Omniverse Connectors · CAD-to-USD · Kit-CAE · script nodes · Pixyz · sim-ready standards · asset library · parametric design · rendering engines · real-time optimisation |
| **T6** | MuJoCo · Gazebo · PyBullet · CFD (OpenFOAM) · Sim2Real gap · SIL/HIL |
| **T7** | URDF/MJCF and its checks · mobile bases · MoveIt 2 · OpenCV · mixed reality |
| **T8** | WMS/WCS/FMS chain · AMR fleet · intralogistics · FAT/SAT and commissioning documents · industrial control basics |
| **T11** | four-pillar twin · closed-loop intelligence · MBSE · scan-to-model · industry map |
| **v2: T1 / T2** | CLI tools · packaging · Git workflows · Linux/hardware setup · Blender bpy add-ons · reusable pipeline tooling |
| **v2: T3 / T4** | mesh-generating models · learning from demonstrations · local vs cloud models · context engineering · tokens · MCP / LangGraph · Replicator, Cosmos, NeMo, cuOpt · Lagrangian / multibody dynamics · numerical methods |
| **v2: T5** | CAD formats + conversion · stage units · retopology · LODs · triangle budgets · instancing · UV / PBR / OmniPBR / MDL · surface reconstruction · parametric assets · SimReady spec · USD schemas · Kit extensions |
| **v2: T6** | fixed joints · centre of mass · cloth vs scripted · cables · conveyors and pushers · physics callbacks · contact / FEM · CUDA / Warp · co-simulation |
| **v2: T8 / T11** | sim-to-PLC over OPC UA · scripts → tool · industrial software map · Docker / Kubernetes |

## 28. How this list was made, and what is missing

- **Read in full:** FY Goals document · resume (June 2026 + robotics draft) · LinkedIn profile notes.
- **Added in v2 (9 Dec 2026):** general skill names from my 2026 work and my own text notes (career skills, tool ideas, to-do, AI retopology plan). Personal items skipped. Only general skills are listed: no company, client or project names and nothing about how my team works, because this repo is public.
- **Read as a sample:** about 140 of about 16,000 phone screenshots. The big folder "JD - Nvidia" is mostly my LinkedIn feed (6,000 images), and only part of it is about robotics. Instagram, Reddit, Chrome and YouTube screenshots were memes and finance, so I skipped them.
- **So:** the real number of topics is probably higher. The most likely gaps are rarely-saved subjects.
- **To get a full list:** run text recognition (OCR) over all the screenshots, then sort by topic. This needs a small tool installed on the PC (OCR). Ask Claude when ready.
- **Not yet checked:** each topic's name and meaning. Every topic still needs a lesson and a quiz before I tick it.
