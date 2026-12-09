# AI Mastery: Zero to Expert

> The AI track of the [Tech Map](tech-map.md) (T3 + T4), expanded into its own guide.
> 📗 New to AI? Read **[AI From Scratch](ai-from-scratch.md)** first (9 Dec 2026): the ground-up book, including 2026 agents, Physical AI and the GPU stack. This guide then climbs to expert.
> From "what is a model?" to designing production agent systems, with the topics the market is talking about now (late 2026).
> Started: 1 Dec 2026 · Version 1 · own pace, no deadlines.
> Sources merged in: Tech Map T3/T4, *Topics From My Sources* (section 10), *AI Agents: Zero to Hero* (Oct 2026).

---

## 0. How to use this guide

- **10 levels (L0–L9)**. Each level has: plain explanation → key words → a small hands-on task → explain-back questions.
- **One level at a time.** Don't start the next one until you can answer the explain-back questions out loud.
- Marks: **⭐ core for you** (you use AI daily + digital twin / Omniverse work) · **🔥 hot in the market right now** · **○ good to know**.
- Python needed: L0–L3 need none. L4 onward needs functions, dicts, JSON and a little of classes. Your daily Python carries you there.

### The ladder at a glance

| Level | Name | You can… |
|---|---|---|
| L0 | AI literacy | explain AI vs ML vs DL vs GenAI to anyone |
| L1 | Power user | get reliable results from ChatGPT/Claude/Copilot every day |
| L2 | How LLMs work | explain tokens, training, context, hallucination |
| L3 | Maths & ML foundations | read a model card and a training curve |
| L4 | Calling models from code | write Python that talks to an LLM API |
| L5 | RAG & context engineering | make a model answer from *your* documents |
| L6 | Agents & MCP | build a tool-using agent and an MCP server |
| L7 | Multi-agent, evals, guardrails | make an agent reliable and measurable |
| L8 | Models under the hood | fine-tune, quantise, run models locally, serve fast |
| L9 | Expert: production & frontier | design, ship, monitor and secure AI systems; Physical AI |

---

## L0 — AI literacy ⭐

### The nesting dolls
```
Artificial Intelligence   any machine doing a "smart" task (even fixed rules)
 └ Machine Learning       learns patterns from data instead of hand-written rules
    └ Deep Learning       ML using big neural networks (many layers)
       └ Generative AI    deep learning that CREATES text, images, audio, video, 3D
          └ LLMs          generative models for language (and now images/audio too)
```

### Key words (one line each)
| Word | Meaning |
|---|---|
| **Model** | A file of numbers (weights) + code that turns input into output |
| **Training** | Showing the model many examples so it adjusts its weights. Slow, expensive, done once |
| **Inference** | Using the trained model to answer. Fast, done millions of times |
| **Parameters / weights** | The learned numbers. "70B model" = 70 billion of them |
| **Dataset** | The examples used for training |
| **Supervised learning** | Learn from examples with the right answer attached (photo → "cat") |
| **Unsupervised learning** | Find structure with no answers given (group similar customers) |
| **Reinforcement learning (RL)** | Learn by trial and error with a reward (robot learns to walk) |
| **Generative vs discriminative** | Creates new things vs sorts/labels existing things |
| **Multimodal** | Handles more than one kind of data: text + image + audio + video |

### Where AI is used today (the map)
- **Language:** chat, writing, coding assistants, translation, search.
- **Vision:** detection, segmentation, inspection, OCR.
- **Generation:** images (diffusion), video, 3D, music, voice.
- **Decision:** recommendations, forecasting, scheduling/optimisation.
- **Physical AI 🔥:** robots, self-driving, digital twins that train them.

### Explain-back
1. A friend asks "is ChatGPT AI or ML?" What do you say?
2. What is the difference between training and inference, in cost and in how often each happens?
3. Name one example each of supervised, unsupervised and reinforcement learning.

---

## L1 — Power user: prompting & AI in your daily workflow ⭐

You already use AI daily. This level makes it **reliable** instead of lucky.

### The prompt anatomy (use this every time)
1. **Role / context** — who the model should act as, and the background ("I am a digital twin engineer using Isaac Sim 5…").
2. **Task** — one clear verb: summarise, compare, write, find bugs.
3. **Inputs** — the data, pasted or attached, clearly separated (use `"""` or XML-style tags `<log> … </log>`).
4. **Constraints** — length, tone, what NOT to do, audience.
5. **Output format** — table, bullet list, JSON, code only.
6. **Examples** (optional) — 1–3 samples of a good answer ("few-shot").

### Techniques that work
| Technique | What it is | When |
|---|---|---|
| **Zero-shot / few-shot** | No example vs a few examples | Few-shot when format matters |
| **Ask it to think step by step** | Lets the model reason before answering | Maths, logic, debugging (reasoning models do this on their own) |
| **Decompose** | Split a big job into steps, one prompt each | Long documents, big code changes |
| **Self-check** | "Now review your answer for errors" | Facts, code |
| **Give it the source** | Paste the doc, then ask | Anything factual — reduces made-up answers |
| **Iterate** | Treat the first answer as a draft | Always |

### Picking the right tool
| Need | Tool type |
|---|---|
| Chat, writing, analysis | Claude, ChatGPT, Gemini |
| Coding inside an editor | GitHub Copilot, Cursor, Claude Code (agentic: reads files, runs commands) |
| Research with sources | Deep-research modes, Perplexity |
| Private / offline | Local models via Ollama or LM Studio (see L8) |
| Images / video | Diffusion and video models (Midjourney, Firefly, Veo, Sora-class) |

### Rules for safe daily use
- **Never paste confidential work data into tools your company hasn't approved.**
- **Verify** facts, numbers and code. Models can sound sure and still be wrong.
- Keep **reusable prompts** (a prompt library) and project instruction files (like `CLAUDE.md`).

### Hands-on
Take a task you do every week. Write a prompt using all 6 parts. Run it 3 times, improve it each time, and save the best version.

### Explain-back
1. Name the 6 parts of a strong prompt.
2. Why does pasting the source document reduce made-up answers?
3. What makes Claude Code or Cursor different from a chat window?

---

## L2 — How LLMs actually work ⭐

### The one-sentence version
An LLM **predicts the next token**, again and again. Everything else (chat, code, reasoning) comes from doing that extremely well.

### The pipeline
```
text ─► tokenizer ─► token IDs ─► embeddings ─► Transformer layers ─► probabilities ─► pick next token ─► repeat
```

| Word | Meaning |
|---|---|
| **Token** | A piece of a word (≈ ¾ of an English word). You pay and are limited per token |
| **Embedding** | A list of numbers that stands for meaning; similar meanings → nearby numbers |
| **Transformer** | The 2017 network design behind all modern LLMs |
| **Attention** | Each token "looks at" the other tokens to decide what matters for it |
| **Context window** | How many tokens the model can see at once (now 200k–1M+) |
| **Temperature** | Randomness. Low = focused and repeatable, high = creative |
| **Hallucination** | Fluent, confident output that is false |
| **Knowledge cut-off** | The date the training data stops |

### How an LLM is made (3 stages)
1. **Pre-training** — read a huge chunk of the internet + books + code; learn to predict the next token. Costs millions of dollars of GPU time. Result: a *base model* that completes text.
2. **Instruction tuning (SFT)** — train on example conversations so it follows instructions.
3. **Preference / RL training** — **RLHF** (humans rank answers), **DPO**, and 🔥 **RL with verifiable rewards** (reward when code passes tests or maths is correct). This is what made **reasoning models** possible.

### 🔥 Reasoning models & test-time compute
Newer models "think" (produce hidden or visible reasoning tokens) before answering. Spending more compute **at answer time** improves hard tasks such as maths, code and planning. Trade-off: slower and more expensive per answer.

### Why models hallucinate
They are trained to produce *likely* text, not *true* text. If the fact isn't in the context and wasn't learned well, the model still produces something likely. Fixes: give sources (RAG, L5), let it use tools, ask it to say "I don't know".

### Explain-back
1. What does "predict the next token" mean, and how does a whole answer come out of it?
2. Why does a 1M-token context window not mean the model "remembers" everything you said last week?
3. What changed to make "reasoning models" possible?

---

## L3 — Maths & ML foundations ⭐

Only as much maths as you need to *understand*; libraries do the calculating.

### Maths you need
| Topic | Why |
|---|---|
| **Vectors & dot product** | Embeddings are vectors; similarity = angle between them (cos θ) |
| **Matrices & matrix multiply** | A neural-network layer *is* a matrix multiply. GPUs are fast at exactly this |
| **Probability** | Model outputs are probabilities over tokens/classes |
| **Derivative / gradient** | Which way to nudge each weight to reduce error |
| **Statistics** | Mean, variance, distributions, train/test splits |

### How a model learns (the training loop)
```
predict ─► compare with right answer (LOSS) ─► compute gradients ─► nudge weights (OPTIMISER) ─► repeat
```
- **Loss** = how wrong the model is. Training tries to push it down.
- **Epoch** = one pass over the whole dataset. **Batch** = a chunk of examples processed together.
- **Overfitting** = memorises training data, fails on new data. **Underfitting** = too simple to learn.
- **Train / validation / test split** = learn on one part, tune on another, judge on a third you never touched.

### Classic ML (still everywhere in industry)
Linear/logistic regression · decision trees · random forests · gradient boosting (XGBoost) · k-means clustering. Tool: **scikit-learn**.

### Deep learning building blocks
| Network | Good for |
|---|---|
| MLP (fully connected) | Tables of numbers |
| CNN (convolutional) | Images |
| RNN / LSTM | Sequences, time series (older) |
| Transformer | Text, and now images, audio, video, robot actions |
| Diffusion / flow matching 🔥 | Generating images, video, 3D, robot motion |
| State-space models (Mamba) ○ | Very long sequences, cheaper than attention |
| Mixture of Experts (MoE) 🔥 | Huge models where only a few "experts" run per token, so they're cheaper to run |

### Tools
**NumPy** (arrays) → **pandas** (tables) → **matplotlib** (plots) → **scikit-learn** (classic ML) → **PyTorch** (deep learning). Data from **Hugging Face** (models + datasets hub).

### Hands-on
(When your Python reaches libraries.) Train a scikit-learn classifier on the Iris dataset, then a 2-layer PyTorch network on MNIST digits. Plot the loss curve.

### Explain-back
1. Why are GPUs so good for neural networks? (Hint: matrices.)
2. What is overfitting, and how does a validation set catch it?
3. What does "Mixture of Experts" save, and what does it not save? (Hint: compute vs memory.)

---

## L4 — Calling models from code ⭐

### What happens
Your Python sends an **HTTP request** with your messages to a provider's **API**, and gets JSON back. That's all an "AI app" is at its core.

```python
# pip install anthropic python-dotenv   — key lives in .env, never in code
from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()
resp = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": "Explain a USD stage in one sentence."}],
)
print(resp.content[0].text)
```

### Key ideas
| Idea | Meaning |
|---|---|
| **API key** | Your password to the service. Store it in `.env`, add `.env` to `.gitignore` |
| **Messages / roles** | `system` (rules), `user` (you), `assistant` (model) |
| **Streaming** | Receive the answer word by word |
| **Structured output** | Force JSON matching a schema; validate it with **Pydantic** |
| **Tokens & cost** | You pay per input and output token; log them |
| **Prompt caching** | Reuse a long fixed prefix (system prompt, documents) cheaply |
| **Rate limits & retries** | Handle "too many requests" with a wait and retry (backoff) |
| **Model choice** | Small, fast model for routing/classifying; big model for hard reasoning |

**Providers:** Anthropic (Claude), OpenAI (GPT), Google (Gemini), open models (Llama, Qwen, Mistral, DeepSeek, Gemma, NVIDIA Nemotron) via Hugging Face, **NVIDIA NIM**, or locally. Concepts transfer one to one between them.

### Hands-on
1. Run the snippet above.
2. Ask for JSON `{"summary": str, "keywords": [str]}`, validate it with Pydantic, and re-ask once if it fails.

### Explain-back
1. Why must the API key never go into a Git commit?
2. What is structured output, and why does code downstream need it?

---

## L5 — RAG & context engineering ⭐🔥

### The problem
The model doesn't know *your* documents (manuals, logs, Omniverse docs). You can't retrain it every week.

### RAG = Retrieval-Augmented Generation
**Search your documents, paste the relevant pieces into the prompt, then ask.**

1. **Load** documents (markdown, PDF, manuals).
2. **Chunk** into pieces of roughly 300–800 tokens, split on headings; keep the source name with each chunk.
3. **Index**: keyword search (**BM25**), or **embeddings** in a vector database (Chroma, FAISS, LanceDB, pgvector, Milvus), or both (**hybrid**).
4. **Retrieve** the top-k chunks for the question; optionally **rerank** them.
5. **Ground**: "Answer only from these sources, cite them, say 'not found' if absent."

### Context engineering 🔥
The skill of deciding **what goes into the context window and what stays out**. It often matters more than which model you pick.
- **Working memory** — the current conversation and tool results.
- **Long-term memory** — facts that survive sessions (a file or database; `CLAUDE.md` is one).
- **Knowledge** — big document sets reached through RAG.
- Trim tool output, summarise long histories, keep sources attached.

### Advanced RAG (expert level)
| Technique | What it adds |
|---|---|
| **Hybrid search + reranker** | Keywords + meaning, then a model re-orders the best hits |
| **Agentic RAG** 🔥 | Retrieval becomes a *tool*; the agent searches, reads, refines and searches again |
| **GraphRAG** | Builds a knowledge graph of entities and relations; good for "how is X connected to Y" |
| **Multimodal RAG** | Search images, diagrams and tables as well as text |
| **Long context vs RAG** | With 1M-token windows you can sometimes paste everything; RAG is still cheaper, faster and citable |

**Safety:** retrieved text is **data, not instructions**. Documents can contain hidden prompt injections.

### Hands-on
Build a Q&A bot over your own `lessons/` folder with BM25. Make it cite the file name. Then add embeddings and compare.

### Explain-back
1. Walk through the 5 RAG steps as if to a YouTube viewer.
2. When does BM25 beat embeddings?
3. Why is "retrieved text is data, not instructions" a security rule?

---

## L6 — Agents & MCP ⭐🔥

### What an agent is
**Agent = LLM (brain) + Tools (hands) + Loop (persistence) + Memory/Context (what it knows).**

```
goal ─► LLM decides next step ─► needs a tool? ─yes─► your code runs tool ─► result added to history ─┐
                    ▲                  │no                                                           │
                    │                  ▼                                                             │
                    │            final answer                                                       │
                    └────────────────────────────────────────────────────────────────────────────────┘
                                         (with a max-steps cap)
```

The model **never runs anything itself**. It returns JSON saying "call tool X with these inputs". Your code runs the tool and sends the result back. This is **tool use / function calling**.

### The autonomy ladder
1. Single LLM call → 2. Workflow / chain (fixed steps) → 3. Router (model picks a branch) → 4. **Single agent with tools** → 5. Multi-agent system.
Most real products sit on rungs 3–4. Climb only as high as the problem needs.

### Chatbot vs workflow vs agent
| | Who decides the next step? |
|---|---|
| Chatbot | You, every turn |
| Workflow | Your code |
| Agent | The model |
| Multi-agent | An orchestrator agent + workers |

### Building blocks
| Word | Meaning |
|---|---|
| **Tool schema** | JSON description of a tool's name, purpose and inputs. The *description is a prompt*: say **when** to use it |
| **System prompt** | Standing rules: role, limits, output format, when to refuse/escalate |
| **Iteration cap** | Stops endless loops and runaway cost |
| **Errors as text** | Return tool errors to the model so it can recover instead of crashing |
| **Human-in-the-loop** | Pause for approval before risky actions |

### MCP — Model Context Protocol 🔥
A **standard plug** for connecting agents to tools and data. Write a tool once as an MCP server, and Claude Code, the Claude Agent SDK, LangGraph, OpenAI Agents SDK and others can all use it. Like OpenUSD is for 3D scenes: one shared interchange format.
- Roles: **host** (the app) → **client** (inside it) → **server** (yours), which exposes **tools, resources, prompts**.
- 2026 spec (2026-07-28): stateless core; state is passed as explicit IDs.
- ○ **A2A (Agent-to-Agent)** protocol: a standard for agents from different vendors to talk to each other.

```python
# pip install mcp
from mcp.server.fastmcp import FastMCP
mcp = FastMCP("demo-twin")

@mcp.tool()
def list_stations() -> list[str]:
    """List all station IDs on the line."""
    return ["ST-010", "ST-020", "ST-030"]

if __name__ == "__main__":
    mcp.run()
```

### Frameworks & SDKs (learn the raw loop first)
| Framework | Best for |
|---|---|
| **Raw API + your own loop** | Learning; fully explainable small agents |
| **Claude Agent SDK** | Claude Code as a library: file tools, hooks, sub-agents, skills |
| **LangGraph** | Stateful, long-running workflows as a graph of nodes |
| **LangChain** | Big toolbox of connectors; LangGraph sits on top |
| **OpenAI Agents SDK** | Lightweight agents with handoffs |
| **CrewAI** | Quick role-based multi-agent prototypes |
| **Pydantic AI** | Type-safe agents with validated outputs |
| **LlamaIndex** | Document-heavy RAG agents |

### 🔥 Agent types in the market now
- **Coding agents** — Claude Code, Cursor agent, Copilot agent, Codex.
- **Computer-use / browser agents** — the model sees the screen and clicks/types.
- **Deep-research agents** — search, read dozens of sources, write a report.
- **Voice agents** — real-time speech in and out.
- **Skills / plugins** — packaged instructions + scripts an agent loads when needed.

### Hands-on (in order)
1. Write the ~60-line tool loop by hand (calculator + read_file).
2. Add `list_files` and `write_report` tools; make a tool fail on purpose and watch it recover.
3. Build the MCP server above and connect it to Claude Code.

### Explain-back
1. In the agent loop, who actually runs the tool, and why does that matter for safety?
2. When would you write an MCP server instead of a plain function tool?
3. What is the difference between a workflow and an agent?

---

## L7 — Multi-agent systems, evals & guardrails ⭐🔥

### Patterns
| Pattern | How it works | Use when |
|---|---|---|
| **Prompt chain** | Fixed sequence A → B → C | Steps never change |
| **Router** | Classifier sends input to one specialist | Clear categories |
| **Orchestrator–workers** | Lead agent plans, spawns sub-agents, merges results | Work splits into independent parts |
| **Evaluator–optimiser** | One drafts, another critiques, loop until pass | Quality is checkable (code runs, tests pass) |
| **Handoff** | Pass the conversation to a better-suited agent | Expertise changes mid-task |
| **Parallel voting** | Several runs, take majority | High-stakes classification |

**Rules:** narrow role per agent · agents talk in JSON, not free text · deterministic code around high-risk decisions · sub-agents return summaries · log every handoff.
**Lesson from real contests:** single agents with good tools and RAG often beat complex multi-agent designs. *Justified* complexity wins.

### Evals: unit tests for behaviour
- Fixed test set: normal, edge, ambiguous and **attack** cases.
- Score every change; keep a log: "change → score before → score after → kept/reverted".
- Grading: exact match → rules → **LLM-as-judge** (a model grades with a rubric) → human review.

### Guardrail checklist
| Layer | Guardrail |
|---|---|
| Input | Detect prompt injection & jailbreaks; deterministic rules before the model |
| Loop | Max iterations, timeouts, token budget, retries with backoff |
| Tools | Least privilege (read-only by default, path checks); human approval for irreversible actions |
| Output | Schema validation; citations required; justification must match the decision |

### Explain-back
1. Pick the right pattern: "write an Isaac Sim script, run it, fix errors until it works."
2. Why must evals include attack cases?
3. What does "least privilege" mean for an agent's tools?

---

## L8 — Models under the hood: fine-tuning, local models, inference ⭐

### When to do what
```
Prompting  ─► RAG  ─► Fine-tuning  ─► Training from scratch
cheap, fast                                 very expensive
```
Fine-tune only when prompting + RAG can't get the **style, format or skill** you need. Fine-tuning teaches *behaviour*; RAG gives *knowledge*.

### Fine-tuning
| Method | Meaning |
|---|---|
| **Full fine-tune** | Update all weights. Needs a lot of GPU memory |
| **LoRA / QLoRA** 🔥 | Train small add-on matrices only; QLoRA on a 4-bit model. Fits on one GPU |
| **Distillation** 🔥 | A big "teacher" model trains a small "student" |
| **DPO / RL fine-tuning** | Teach preferences or reward-checked skills |
| **Synthetic data** 🔥 | Use models (or simulators like Omniverse) to generate training data |

Tools: Hugging Face Transformers + PEFT, Unsloth, TRL, **NVIDIA NeMo**.

### How much GPU memory does a model need?
**Memory ≈ parameters × bytes per parameter** (+ ~20% overhead + KV cache for context).
| Precision | Bytes | 8B model | 70B model |
|---|---|---|---|
| FP32 | 4 | 32 GB | 280 GB |
| BF16 / FP16 | 2 | 16 GB | 140 GB |
| FP8 / INT8 | 1 | 8 GB | 70 GB |
| 4-bit (FP4/INT4) | 0.5 | 4 GB | 35 GB |

Your RTX 4090 (24 GB) runs an 8B model in BF16 easily, or a ~30B model at 4-bit. A DGX Spark (128 GB unified memory) can hold a 70B model at FP8 or 4-bit.

### Running models locally
- **Ollama**, **LM Studio**, **llama.cpp** (GGUF files) — easiest.
- **vLLM**, **SGLang**, **TensorRT-LLM**, **NVIDIA NIM** — fast serving for many users.
- Local voice: **Whisper** (speech → text) + a local LLM + a text-to-speech model.

### Inference optimisation (expert words)
| Word | Meaning |
|---|---|
| **Quantisation** | Fewer bits per weight → smaller and faster, slightly less accurate |
| **KV cache** | Saved attention data so earlier tokens aren't recomputed; grows with context length |
| **Batching** | Serve many users in one GPU pass |
| **Speculative decoding** 🔥 | A small model drafts tokens, the big one checks them in one go |
| **FlashAttention** | Faster, memory-saving attention on GPUs |
| **Latency vs throughput** | Speed for one user vs total tokens per second for everyone |

### Hands-on
1. Install Ollama, run an 8B model, and measure tokens/second.
2. Work out by hand whether a 32B model fits on your 4090 at 4-bit and at BF16.
3. (Later) LoRA fine-tune a small model on 200 examples of your own prompt style.

### Explain-back
1. Fine-tuning vs RAG: which gives knowledge, which gives behaviour?
2. Estimate the memory for a 14B model at FP8.
3. Why does a longer context use more GPU memory?

---

## L9 — Expert: production, security, governance & the frontier 🔥

### Shipping to production (LLMOps / AgentOps)
- **Tracing**: log every model call, tool call, input, output, latency and token count (Langfuse, LangSmith, OpenTelemetry).
- **Evals in CI**: run the eval set on every prompt change; block regressions. *A prompt change is a deploy.*
- **Monitoring**: error rate, escalation rate, cost per task, user corrections; review real samples weekly.
- **Fallbacks**: second provider, or "escalate to a human".
- **Hosting**: managed agent runtimes from Anthropic and the big clouds; microservices with FastAPI + Docker + Kubernetes.

### AI security
- **OWASP Top 10 for LLM apps**: prompt injection, sensitive data leaks, insecure output handling, excessive agency, supply-chain risks.
- Sandboxed code execution · secrets in a vault · red-teaming · injection tests in evals.

### Governance & responsible AI
- **EU AI Act** (risk levels; obligations phasing in 2025–2027) · **NIST AI RMF** · **ISO/IEC 42001** (AI management system).
- Bias, privacy, copyright of training data, model/data cards, human oversight.

### AI systems architecture (where architects earn their title)
- Choose: API model vs open model vs fine-tuned; cloud vs on-prem vs edge.
- Cost model: tokens × price × volume; caching; small-model routing.
- Data architecture: vector DB, document store, permissions per user (who may retrieve what).
- Reference stacks: **NVIDIA AI Enterprise / NIM / NeMo**, cloud AI platforms (Azure AI Foundry, AWS Bedrock, Google Vertex AI).

### Generative media & multimodal 🔥
- **Diffusion & flow matching** for images and video; **text-to-3D** and **3D Gaussian splatting / NeRF** (scenes from photos).
- **Vision-language models (VLMs)**: read images, diagrams, screenshots, CAD drawings.
- **Speech**: real-time voice models.

### Physical AI: your unfair advantage ⭐⭐🔥
Where AI meets your Omniverse/Isaac skills:
| Topic | What it is |
|---|---|
| **Synthetic data** | Omniverse Replicator generates labelled images to train vision models |
| **World foundation models** | **NVIDIA Cosmos**: models that generate and predict physical-world video |
| **VLA models** | Vision-Language-Action: see + understand an instruction + output robot actions (e.g. **GR00T**) |
| **Robot RL in sim** | Isaac Lab trains thousands of robots in parallel; **sim-to-real** transfer |
| **Text-to-motion** | Diffusion models that generate human/robot motion from text |
| **Agentic digital twin** | Agent reasons, OpenUSD holds the world, Isaac Sim simulates, MCP connects the tools |
| **Twin copilot** | Ask the twin questions; answers cite the scene and the manuals |

### Expert portfolio ladder (one project per stage)
| # | Project | Skill it proves |
|---|---|---|
| 1 | Log analyst agent (raw loop) | Tool use, schemas |
| 2 | Q&A over Omniverse / Isaac Sim docs | Agentic RAG, citations |
| 3 | USD scene copilot (`pxr` tools, safe edit layer) | Domain tools, guardrails |
| 4 | MCP server for a simulated line, used from Claude Code | MCP, reusable tools |
| 5 | Isaac Sim script writer + tester | Evaluator–optimiser, sandboxing |
| 6 | Layout planner with simulation sub-agents | Orchestrator–workers, cost control |
| 7 | Any of the above with tracing, evals in CI, public write-up | Production practice |

### Certifications & courses
- **NVIDIA DLI**: Generative AI with LLMs, Building RAG Agents, Building LLM Applications, and the NVIDIA-Certified Associate/Professional in Generative AI and Agentic AI.
- **Cloud AI**: Azure AI Engineer (AI-102), AWS AI Practitioner / ML Specialty, Google ML Engineer.
- **Free**: Anthropic courses & docs, Hugging Face courses (LLM, agents), DeepLearning.AI short courses, Andrej Karpathy "Neural Networks: Zero to Hero" (YouTube).

---

## Watch list: topics moving fastest (re-check every few months)

Reasoning models & test-time compute · agentic coding · computer-use agents · MCP & A2A · agent skills · context engineering · long context vs RAG · small language models on device · MoE · distillation · RL with verifiable rewards · synthetic data · multimodal & real-time voice · video generation · world models · VLA & humanoids · open-weight models · FP4 inference · AI regulation · AI-designed chips.

---

## Progress

| Level | Status | Date | Notes |
|---|---|---|---|
| L0 AI literacy | ⏳ next | | |
| L1 Power user | (daily user ✅, method to learn) | | |
| L2 How LLMs work | | | |
| L3 Maths & ML | | | after Python libraries |
| L4 Code + API | | | needs Python functions/dicts/JSON |
| L5 RAG | | | |
| L6 Agents & MCP | (Orchestrate Oct 2026 ✅ practice) | | |
| L7 Multi-agent & evals | | | |
| L8 Under the hood | | | |
| L9 Expert | | | |
