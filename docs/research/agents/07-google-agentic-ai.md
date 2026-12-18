# Google and agentic AI: the offering and the strategy, December 2026

Part 7 of the research set on AI agents. Other documents cover the general framework landscape and AWS. This one goes deep on Google: what it sells and gives away for building and running agents, how the main runtime pieces work, and what its own statements say about where it is heading.

## How this was checked

- **Date:** 18 December 2026.
- **Method:**
  - Web search was used only to find primary sources. Every claim in the body comes from a page fetched that day: Google Cloud documentation (`docs.cloud.google.com`), the Google Cloud blog, `blog.google`, the Google Developers blog, Google AI Studio documentation (`aistudio.google.com/docs`, which `ai.google.dev` now redirects to), `adk.dev` (which `google.github.io/adk-docs` now redirects to), the A2A specification site, the Linux Foundation and the FIDO Alliance.
  - Licences, release tags and dates for open source projects were read from the GitHub API (`gh api repos/...`) on 18 December 2026. Star counts and version numbers are a snapshot and will drift.
  - Pages were read through a summarising fetch tool. Where a figure mattered and looked surprising (for example Google Cloud's revenue growth in Q3 2026), the raw page was downloaded and the sentence checked by text search.
  - Secondary sources (press, aggregators, Wikipedia) are used only where no primary source could be found, and are marked "secondary".
- **Vendor figures** (cold-start times, token volumes, customer results, benchmark scores) are Google's claims, reported as claims.
- **Interpretation** is labelled as such. Anything unverified or conflicting is in "Loose ends" at the bottom, not stated as fact in the body.
- **Naming warning.** Google renamed much of this in 2025 and 2026, sometimes more than once. Section 1.1 gives the current names and the old ones, so that older tutorials can still be followed.

## Contents

1. [The map in layers](#1-the-map-in-layers)
2. [Each product](#2-each-product)
3. [Architecture deep look: Agent Runtime, ADK and A2A](#3-architecture-deep-look-agent-runtime-adk-and-a2a)
4. [Google's strategy, from its own sources](#4-googles-strategy-from-its-own-sources)
5. [For someone specialising in search](#5-for-someone-specialising-in-search)
6. [Loose ends](#loose-ends)
7. [References](#references)

---

## 1. The map in layers

Google's agent offering stacks into five layers. Lower layers are sold to developers and platform teams; the top two are sold to employees and consumers, and are themselves built on the lower layers.

```mermaid
flowchart TB
    subgraph L5[5. Assistants for people]
        GA[Gemini app, about 1 billion users]
        GB[Gemini for business: the Gemini agent, minis, skills<br/>formerly Gemini Enterprise, formerly Agentspace]
        AIM[AI Mode in Search]
    end
    subgraph L4[4. Ready-made agents]
        DR[Deep Research and Deep Research Max]
        CA[Coding: Antigravity, Gemini CLI, Code Assist<br/>Jules wound down 2026]
        SEC[Security agents, CodeMender]
        AG[Agent Garden templates, partner agents]
    end
    subgraph L3[3. Runtime and governance: Gemini Enterprise Agent Platform<br/>formerly Vertex AI]
        RT[Agent Runtime<br/>formerly Agent Engine]
        SM[Sessions and Memory Bank]
        GOV[Agent Identity, Registry, Gateway, Model Armor]
        OPT[Evaluation, simulation, observability]
        MA[Managed Agents API, Antigravity harness]
    end
    subgraph L2[2. Build tools and protocols]
        ADK[ADK: Python, TypeScript, Go, Java, Kotlin]
        GK[Genkit]
        AS[Agent Studio, low code]
        PR[A2A at the Linux Foundation<br/>AP2 at the FIDO Alliance<br/>MCP: 50+ managed servers, MCP Toolbox]
    end
    subgraph L1[1. Models and infrastructure]
        GM[Gemini 4: Carbon, Argon, Neon, Hydrogen<br/>Gemini 3.x Flash and Flash-Lite, Live, Decision]
        CU[Computer Use tool]
        MG[Model Garden: 200+ models incl. Claude, Gemma]
        TPU[TPUs: Trillium, Ironwood, TPU 8t and 8i]
        GS[Grounding with Google Search, Agent Search, Vector Search]
    end
    L5 --> L4 --> L3 --> L2 --> L1
```

Sources for every box are in section 2.

### 1.1 Current names and old names

| Current name (December 2026) | Older names you will meet | Source |
|---|---|---|
| Gemini Enterprise Agent Platform, shortened in the docs to "Gemini platform" or "Agent Platform" | Vertex AI, Vertex AI Agent Builder | [2], [4], [12] |
| Agent Runtime | Vertex AI Agent Engine (the old name survives in the ADK memory URI `agentengine://` and in one docs link title) | [5], [6], [18] |
| Agent Search | Vertex AI Search | [59] |
| Gemini for business (product), Google Gemini Business (mobile app) | Gemini Enterprise (still the edition and contract name), Google Agentspace | [30], [31], [32] |
| Antigravity CLI (for consumer and individual users) | Gemini CLI (still maintained for enterprise licences) | [48], [49] |

Google announced the Agent Platform on 22 April 2026 as "the evolution of Vertex AI", and said that "all Vertex AI services and roadmap evolutions will be delivered exclusively through the Agent Platform" [2]. The product page now heads itself "Gemini platform and APIs for enterprise builders" and only the documentation URLs still say `gemini-enterprise-agent-platform` [4]. The Agentspace console became Gemini Enterprise on 9 October 2025 [30]. The Gemini Enterprise mobile app was renamed Google Gemini Business on 8 December 2026, and the product page is branded "Gemini for business", while existing "Gemini Enterprise customers" keep their contracts [30], [31].

---

## 2. Each product

Status labels are Google's own. "Not stated" means the primary page fetched did not give one.

### 2.1 Layer 1: models and infrastructure

#### Gemini models

| Model | What it is, per Google | Status and date | Source |
|---|---|---|---|
| Gemini 4 Argon | "our latest frontier model", first of the Gemini 4 family; 1M unified input-output token limit; introductory API price $2 / $10 per million input / output tokens, rising to $4 / $20 after 30 November 2026 | Announced 13 October 2026; changelog says Argon GA 13 October, then deprecated 15 December 2026 with requests routed to Carbon | [37], [35] |
| Gemini 4 Carbon | "frontier performance in cybersecurity capabilities and long-horizon agentic workflows"; uses more tokens to reason and verify; first given to cyber defenders through the Fairwind Program | GA 10 November 2026 | [38], [35] |
| Gemini 4 Neon | middle of the family, "built for complex coding, analytical reasoning, and production-grade enterprise workflows"; 1M-token context; $3 / $15 | GA 18 November 2026 | [40], [35] |
| Gemini 4 Hydrogen | "our daily driver for agentic workflows"; $1.50 / $7.50 flat across a 1M-token window; adds an `xhigh` thinking level; default model for the Antigravity agent | GA 12 November 2026 | [39], [35] |
| Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite | fast tiers | Stable | [36] |
| Gemini 3.1 Pro | previous Pro tier | Still `gemini-3.1-pro-preview` | [36] |
| Gemini Decision 1 and 2 | "Frontier model for fast, calibrated multimodal decisions", with a Decisions API | Decision 1 on 11 November 2026, Decision 2 on 15 December 2026 | [35], [41] |
| Gemini 4 Live, Gemini Live 1, Live Duplex 1 | real-time audio models; Live 1 GA with WebRTC and WebSocket streaming in the Live Interactions API | 2 and 16 December 2026 | [35], [36] |

The Gemini 2.5 Pro and 2.5 Flash models were deprecated with routing to newer models from 1 December 2026 [35]. The models are proprietary; only the Gemma family is open-weights [2].

#### Computer use

- The **Gemini 2.5 Computer Use** model was released in public preview on 7 October 2025, built on Gemini 2.5 Pro, "primarily optimized for web browsers", not yet for desktop control [43]. That preview model is now listed as shut down [36].
- It has been replaced by a **Computer Use tool** that the changelog says went GA "across Interactions and GenerateContent APIs" on 30 October 2026 [35]. The tool works with Gemini 4 Carbon, Neon and Hydrogen, Gemini 3.8 Flash, 3.5 Flash-Lite and 3 Flash Preview, and covers browser, mobile and desktop environments [42].
- The loop: your client sends a prompt, a screenshot and the tool configuration; the model returns a function call such as `click` with coordinates on a normalised 1000 x 1000 grid and an `intent`; your client executes it (for example with Playwright) and returns a new screenshot [42]. Each call can carry a `safety_decision` of allowed, `require_confirmation` or blocked, and the docs warn the tool "may contain errors and security vulnerabilities" [42].

#### Model Garden

The Agent Platform's Model Garden offers "more than 200" models, including Gemini, Gemma 4, and Anthropic's Claude Opus, Sonnet and Haiku [2]. At Next '26 Google listed Claude Opus 4.7 [1]; by 9 December 2026 admins of Gemini for business could add Claude Opus 5.5 and Sonnet 5.5, with OpenAI models in preview the following week [34].

#### TPUs

| Generation | Status on the TPU page | Google's figures | Source |
|---|---|---|---|
| Trillium (6th) | GA | 4.7x peak compute per chip over v5e | [56] |
| Ironwood (7th) | GA | 9,216 chips per pod, 42.5 exaflops, 4x per-chip performance over Trillium | [56] |
| TPU 8t (8th, training) | Coming soon | 9,600 chips per superpod | [56], [1] |
| TPU 8i (8th, inference and RL) | Coming soon | 80% better performance per dollar for low-latency inference on large mixture-of-experts models; KV caches held "entirely on-silicon" | [56], [1] |
| TPU 8tx, TPU 8i Max | Coming soon | 8tx for confidential inference "alongside their most sensitive data" | [56] |

The TPU page describes TPUs as powering "the multi-step reasoning data demands of Agentic AI" [56]. In October 2025 Pichai said Anthropic had shared plans to access up to 1 million TPUs [57].

### 2.2 Layer 2: build tools and protocols

#### Agent Development Kit (ADK)

- **What:** an open source framework for building single agents and multi-agent systems, announced 9 April 2025 at Cloud Next 2025; Google said it is the framework behind agents in its own products such as Agentspace and Customer Engagement Suite [19].
- **Licence:** Apache-2.0 for all five SDK repositories [16], [17].
- **Languages and latest releases on 18 December 2026** [15], [17]:

| Language | Package | Repository | Latest release |
|---|---|---|---|
| Python | `google-adk` | google/adk-python | v2.17.1, 17 December 2026 |
| TypeScript | `@google/adk` | google/adk-js | `integrations-v2.7.0`, 18 December 2026 |
| Go | `google.golang.org/adk/v2` | google/adk-go | v2.11.0, 18 December 2026 |
| Java | `com.google.adk:google-adk` | google/adk-java | v2.0.0, 14 December 2026 |
| Kotlin | `com.google.adk:google-adk-kotlin-core` | google/adk-kotlin (created May 2026) | v2.1.0, 15 December 2026 |

- **Scale claim:** "More than six trillion tokens are processed monthly on Gemini models through ADK" (April 2026) [2].
- Next '26 added a graph-based framework for networks of sub-agents, multimodal streaming, and an interface for coding agents to build, evaluate and deploy agents [2]. `adk.dev` says "ADK Java 2.0 and ADK Kotlin 2.0 both available with graph workflow support" [15].
- The internals are in section 3.2.

#### Agent Studio

A low-code visual builder in the Agent Platform; agents built there can be exported to ADK code [2]. Listed in the docs [5]. Status not stated.

#### Genkit

Google's other open source agent SDK, from the Firebase team: "an open-source AI SDK and toolkit for building full-stack agentic experiences" [54]. TypeScript/JavaScript, Go and Dart are GA; Python is in preview [54]. Apache-2.0 [54]. Latest Go release `go/v1.15.0`, 14 December 2026 [17].

*Interpretation:* ADK targets back-end agent systems deployed to Google Cloud; Genkit targets app developers adding AI features to web and mobile apps. Both now speak MCP.

#### Agent2Agent protocol (A2A)

- Announced by Google on 9 April 2025 with more than 50 technology partners, as a complement to MCP: "MCP supplies agents with tools and context, while A2A handles communication between agents" (summary of [20]).
- **Donated to the Linux Foundation:** the Agent2Agent project was announced on 23 June 2025 at Open Source Summit North America; Google contributed the specification, SDKs and developer tooling. Google's post names AWS, Cisco, Google, Microsoft, Salesforce, SAP and ServiceNow as founding members [21]. The Linux Foundation's own release does not carry a formal founding-member list [22].
- **Version:** v1.0.0 tagged 12 March 2026, v1.0.1 on 28 May 2026 [25]. The specification site says "Copyright 2026 The Linux Foundation" and is Apache-2.0 [23].
- **SDKs:** Python, Go, Java, JavaScript, .NET and Rust [24].
- Design details in section 3.3.

#### Agent Payments Protocol (AP2)

- Announced 16 September 2025 with "more than 60 organizations" [26]. Core idea: **mandates**, "tamper-proof, cryptographically-signed digital contracts", signed with verifiable credentials. An **Intent Mandate** captures what the user asked for and the rules (price limits, timing); a **Cart Mandate** records the exact items and price the user approved; the chain runs "from intent, to cart, to payment" [26].
- Usable "as an extension of the Agent2Agent (A2A) protocol and Model Context Protocol (MCP)"; an A2A x402 extension was launched with Coinbase and others for stablecoin payments [26].
- **Donated to the FIDO Alliance** on 29 April 2026, with v0.2 adding "Human Not Present" payments, where an agent buys within limits the user pre-authorised [27]. Not the Linux Foundation.
- Licence Apache-2.0; repository google-agentic-commerce/AP2, latest release v0.2.0 (28 April 2026); the SDK is Python only and not yet on PyPI [28], [17].

#### MCP across Google Cloud

- **Managed remote MCP servers:** at Next '26 Google said "50+" Google-managed MCP servers were "generally available or in preview, with more on the way" (blog dated 29 April 2026) [51]. Named servers include GKE, Cloud Run, Compute Engine, Cloud Logging and Monitoring, Spanner, AlloyDB, Cloud SQL, Firestore, Bigtable, BigQuery, Pub/Sub, Managed Kafka, Cloud Storage, Knowledge Catalog, Maps Grounding Lite, Workspace (Gmail, Drive, Calendar, Chat) and Google Pay [51]. Per-server status is on the supported-products page [52].
- **Governance:** IAM deny policies on MCP tool use, Model Armor in line against prompt injection and exfiltration, Agent Registry as a directory of agents, MCP servers and tools, and OpenTelemetry traces plus Cloud Audit Logs [51].
- **MCP Toolbox for Databases** (repository renamed from `genai-toolbox` to `googleapis/mcp-toolbox`): an open source MCP server for databases, configured with `tools.yaml` or run with `--prebuilt=<database>`. It supports Google databases and others including PostgreSQL, MySQL, Oracle, MongoDB, Redis, Elasticsearch, Neo4j, Snowflake and Trino [53]. Apache-2.0; v1.21.0 released 18 December 2026 [53], [17].

### 2.3 Layer 3: runtime and governance (Gemini Enterprise Agent Platform)

The platform is organised as Build, Scale, Govern and Optimise [4], [5]. Most components were announced on 22 April 2026 [2]; on 30 July 2026 Google said "our most popular capabilities are available for everyone, from Agent Runtime to Agent Identity", and called the list "newly generally available features" [3].

| Component | What it is, per Google | Status | Source |
|---|---|---|---|
| Agent Runtime | Managed hosting for agents; Google claims "sub-second cold starts"; agents can run "continuously for up to 7 days" | GA (July 2026) | [2], [3], [6] |
| Sessions | Conversation history as events, per user and app | Not stated on the docs page | [9] |
| Memory Bank | Long-term memory generated from conversations; Memory Profiles; structured schemas | GA (July 2026) | [2], [3], [8] |
| Code Execution / Agent Sandbox | "a secure, isolated, and managed sandbox environment"; also for computer-use tasks | Not stated | [2], [6] |
| Managed Agents API | One API call creates an agent "Powered by the Antigravity harness" in a sandbox with no network by default | Preview | [14] |
| Agent Identity | "a unique, SPIFFE-formatted ID", a native IAM type bound to the runtime | GA (July 2026) | [3], [12] |
| Agent Registry | "single library for all the AI agents, servers, and connections" | Listed with the GA group; status not explicit | [3], [12] |
| Agent Gateway | Policy enforcement point for agent traffic, IAM conditions and natural-language rules, Model Armor in line | Listed with the GA group; status not explicit | [3] |
| Agent Anomaly Detection, Threat Detection, Security dashboard | Statistical models and LLM-as-judge flag unusual reasoning; findings in Security Command Center | Not stated | [2], [11] |
| Agent Evaluation, Simulation, Optimizer | Multi-turn autoraters, synthetic users, failure clustering | Not stated (Harbor sandbox evaluation is Preview) | [2], [3], [10] |
| Agent Observability | OpenTelemetry traces, logs, metrics, dashboards, topology | Not stated | [3], [11] |
| Agent Garden | Curated sample agents and templates | Preview | [13] |
| RAG Engine, Vector Search, Skill Registry | Retrieval and skill components listed under Build | Not stated | [5] |

### 2.4 Layer 4: ready-made agents

| Product | What it is | Status | Licence | Source |
|---|---|---|---|---|
| Google Antigravity | "agentic development platform": editor, a Manager surface for many parallel agents, and Artifacts (plans, screenshots, recordings) for review. Launched 20 November 2025 in free public preview with Gemini 3 Pro, Claude Sonnet 4.5 and GPT-OSS. Antigravity 2.0 at I/O 2026 (May 2026) added a desktop app, a CLI and an SDK, and an integration with the Agent Platform. Later: `/swarm` (preview) and Orchestrator, which switches between Carbon and Hydrogen in a session | Available; free for individual developers; no formal stage stated on the site | Not stated | [45], [46], [47], [38], [39] |
| Gemini CLI | Open source terminal agent. Free individual and Google AI Pro/Ultra access "moved to Antigravity CLI on June 18, 2026"; the repository is now maintained for Code Assist Standard/Enterprise and Vertex users and is "not optimized for Gemini 4+" | Active for enterprise; v0.74.1 on 17 December 2026 | Apache-2.0 | [48], [17] |
| Gemini Code Assist | IDE assistant. Individual tiers stopped serving on 18 June 2026; Standard and Enterprise "subject to a separate deprecation schedule" | Individual tiers ended; enterprise editions continue for now | Proprietary | [49] |
| Jules | Asynchronous coding agent. The changelog entry "Jules Turndown" (29 October 2026): "Jules will wind down on December 31, 2026", read-only after 11 November 2026 | Winding down | Proprietary | [50] |
| Gemini Deep Research (API) | Agent available "exclusively" through the Interactions API with background execution; two versions, `deep-research-preview-04-2026` and `deep-research-max-preview-04-2026`; tools: Google Search, URL Context, Code Execution, MCP servers, File Search | Preview | Proprietary | [44], [36] |
| Deep research in Gemini Enterprise | Pre-built Google agent "for specialized jobs like deep research and data insights" | Launched with Gemini Enterprise, October 2025 | Proprietary | [29] |
| Security agents | Threat Hunting, Detection Engineering and Third-Party Context agents (Next '26); CodeMender, a managed code security agent | Not stated | Proprietary | [1], [3] |
| Project Mariner | Browser agent from Google Labs (2025). **Secondary sources** report that Google ended the service on 4 May 2026 and pointed users to the Gemini agent; the Labs page fetched on 18 December showed no status text | Reported ended | Proprietary | [61] |
| Firebase Studio | Browser-based app-building workspace: "new workspace creation and user signup are no longer supported"; existing workspaces continue; still labelled Preview | Closed to new users | Proprietary | [55] |

### 2.5 Layer 5: assistants for people

- **Gemini Enterprise (October 2025):** launched 9 October 2025 as "the new front door for AI in the workplace", unifying Gemini models, a no-code workbench, pre-built Google agents, connectors (Workspace, Microsoft 365, Salesforce, SAP), central governance and a partner ecosystem; it named MCP, A2A and AP2 [29]. It absorbed Agentspace the same day [30].
- **The Gemini agent (October 2026):** at Gemini at Work on 8 October 2026 Thomas Kurian announced "the Gemini agent: your new single, universal agent for work", which "chooses the best model for the job" across Gemini and Claude models; it runs inside an Agent Sandbox and all traffic "passes through Agent Gateway"; skills are reusable instructions that teams can publish to a company registry [33]. Financial Services and Legal specialisations were "now in preview" [33].
- **Global expansion (December 2026):** on 9 December 2026 Pichai announced global availability on web and mobile, inside Workspace including Gmail's AI Inbox, connectors to Jira, Microsoft 365, Salesforce, ServiceNow and Slack, and "minis" (personal and team coworker agents, in preview; team minis get their own Workspace accounts) [34].
- **Editions and prices** on the Gemini for business page: Team Standard from $20 per seat per month billed annually, Team Premium from $100, Enterprise from $30, and pay-as-you-go [31].
- **Gemini app:** "now at one billion users" (October 2026) [58]. A consumer personal-agent experience is "coming soon" [34].

---

## 3. Architecture deep look: Agent Runtime, ADK and A2A

### 3.1 How the pieces fit at run time

```mermaid
flowchart LR
    U[User or calling agent] -->|HTTPS, WebSocket bidi streaming, or A2A| GW[Agent Gateway<br/>IAM conditions, Model Armor]
    GW --> RT
    subgraph RT[Agent Runtime instance]
        C[Your agent container<br/>ADK, LangGraph, LangChain, AG2,<br/>LlamaIndex, A2A or custom<br/>listens on 0.0.0.0:8080]
    end
    C -->|model calls| M[Gemini or Model Garden model]
    C -->|tools| T[MCP servers, APIs, Code Execution sandbox]
    C <-->|events, state| S[Sessions]
    S -->|GenerateMemories| MB[Memory Bank]
    C -->|retrieve memories| MB
    C -.->|OpenTelemetry spans, logs, metrics| O[Cloud Trace, Logging, Monitoring]
    O -.-> EV[Evaluation and anomaly detection]
    ID[Agent Identity: SPIFFE ID] -.-> C
```

Each box is described in the subsections below with its source.

#### Runtime model and deployment

- **Frameworks:** ADK, LangChain, LangGraph, LlamaIndex Query Pipeline, A2A, AG2 and custom agents [6]. A2A agents and LlamaIndex are marked Preview [7].
- **Six ways to deploy** [7]:
  1. Developer Connect from a linked Git repository (Python only, "Recommended").
  2. A public Git repository (Python only).
  3. Source files packed into a `tar.gz` of at most 8 MB (Python only).
  4. A Dockerfile, any language; the container must "listen for HTTP requests on 0.0.0.0 on port 8080".
  5. A prebuilt container image from Artifact Registry, any language.
  6. The SDK, which pickles an in-memory agent object and stages it in Cloud Storage.
- **Scaling parameters** [7]:

| Parameter | Range | Default |
|---|---|---|
| `min_instances` | 0 to 75 | 1 |
| `max_instances` | 1 to 1000 (1 to 100 under VPC-SC or PSC-I) | 100 |
| CPU | 1, 2, 4, 6 or 8 | 4 |
| Memory | 1 Gi to 32 Gi | 4 Gi |
| `container_concurrency` | recommended 2 x CPU + 1 | 9 |
| keep-alive probe | 900 to 3600 s (Preview) | 900 s |

- **Long-running work:** Google says agents can run "continuously for up to 7 days" [3].
- **Enterprise controls:** VPC Service Controls, CMEK and data residency at rest are supported by Agent Runtime, evaluation, Sessions, Memory Bank and Code Execution; CMEK only on single-region endpoints; multi-region `us` and `eu` endpoints and a `global` endpoint exist [6].

*Interpretation:* this is a container-hosting model with an agent-specific contract on top (HTTP on port 8080 plus a runtime contract), much like Cloud Run. The "any language via container" route is how Go, Java and TypeScript ADK agents reach the managed runtime, since the source-based routes are Python only.

#### Sessions

A session is "the chronological sequence of messages and actions (events) for a single, ongoing interaction" [9]. The data model is session, events (with a flexible schema), and state that matters only during the conversation [9]. API methods: `CreateSession`, `GetSession`, `ListSessions`, `UpdateSession`, `DeleteSession`, `AppendEvent`, `ListEvents` [9]. ADK agents deployed to the platform get session management automatically [9]. Custom Session IDs, for mapping sessions to CRM or database records, were announced in April 2026 [2].

#### Memory Bank

```mermaid
sequenceDiagram
    participant A as Agent
    participant S as Sessions
    participant MB as Memory Bank
    participant L as LLM (extraction)
    A->>S: AppendEvent (each turn)
    A->>MB: GenerateMemories(session) or CreateMemory(fact)
    MB->>L: extract meaningful facts
    L-->>MB: candidate memories
    MB->>MB: consolidate with existing memories for this scope
    Note over MB: optional TTL removes stale memories
    A->>MB: retrieve (all, or similarity search) within the user's scope
    MB-->>A: memories for the prompt
```

- **Generation** uses an LLM in two steps: extraction of the meaningful information, then consolidation "with existing memories" so they can change over time [8]. It can run in the background, be triggered by event ingestion, and be steered with topics and few-shot examples [8].
- **Scope:** memories are isolated per identity, and retrieval (all, or similarity search) stays within that scope [8].
- **TTL:** "Set a time to live (TTL) on memories to ensure stale information is automatically deleted" [8].
- **Memory Profiles** for "high-accuracy details with low latency" (April 2026) and structured schemas (July 2026) [2], [3].
- **In ADK:** `InMemoryMemoryService` (keyword matching, nothing persisted) for prototyping, and `VertexAiMemoryBankService` for Memory Bank; agents read memory through `preload_memory` (every turn) or `load_memory` (when the model decides), and write with `add_session_to_memory`, often from an after-agent callback [18].
- **Data retention:** deleting the Agent Runtime instance deletes its built-in Memory Bank memories (from a Google docs search snippet; see Loose ends).

#### Evaluation

- The workflow: define eval cases, run inference, record traces, compute metrics, analyse, optimise [10].
- Metrics can be reference-based (for example Exact Match) or reference-free (for example Helpfulness), and include Task Success, Safety and `coding_quality_v1`; raters can be prebuilt or custom [10]. Google describes the metric options as "pre-built, custom Python, LLM-as-a-judge, or adaptive rubrics co-developed with Google DeepMind" [3].
- Multi-turn autoraters "evaluate the logic of an entire conversation, not just a single response" [2].
- **Simulation:** simulated users generated from the agent's instructions and tool definitions; environment simulation can inject mocked data, HTTP 503 errors or latency spikes [10]. Evaluation in Harbor sandboxes, including an `antigravity-cli` harness, is Preview [10].
- Google's stated design point: "the metric you iterate against while building is the same one grading the agent after it ships" [3].

#### Observability

- Agents must send telemetry "in the OpenTelemetry format", following OpenTelemetry's generative AI semantic conventions [11].
- Traces are a directed acyclic graph of spans in Cloud Trace, typically searchable within seconds; logs stream to Cloud Logging; metrics are sampled every 60 to 120 seconds with up to 180 to 420 seconds of dashboard delay [11].
- Per-agent dashboards cover sessions, tokens, latency percentiles, errors, evaluation monitors, per-model and per-tool figures, and container usage; a Topology view shows dependencies [11].
- Agent Anomaly Detection raises `AGENT_SESSION_ANOMALY` findings in Security Command Center; initial enablement takes about 40 minutes [11].

### 3.2 ADK's programming model

From `adk.dev` [15] and the memory docs [18]:

- **Agents:** LLM agents, managed agents, and workflow agents (sequential, loop, parallel) that run sub-agents deterministically.
- **Graph workflows:** routes, data handling, human input, retries and dynamic workflows; added across languages in the 2.x line.
- **Tools:** function tools, MCP tools and OpenAPI tools.
- **Events:** "Every user message, model response, tool call, approval, and state change is captured as a structured Event". The same event log is what Sessions stores and what evaluation and tracing read.
- **Sessions, state, memory and artifacts:** pluggable services, with in-memory versions for local work and managed versions on the Agent Platform.
- **Callbacks:** listed as a core concept; the memory docs also mention plugins with an `AfterRunCallback` [18].
- **Evaluation:** "Test trajectories and score quality before every release."
- **Deployment targets:** Agent Runtime, Cloud Run and GKE.

```mermaid
flowchart TB
    R[Runner] --> RA[Root agent]
    RA --> W{Workflow agent<br/>sequential, parallel, loop<br/>or graph}
    W --> A1[LLM agent: planner]
    W --> A2[LLM agent: worker]
    A2 --> T1[Function tool]
    A2 --> T2[MCP toolset]
    A2 --> T3[OpenAPI tool]
    R <--> SS[SessionService: events and state]
    R <--> MS[MemoryService]
    R <--> AS[ArtifactService]
    R -.-> CB[Callbacks and plugins]
```

*Interpretation:* ADK's core abstraction is an event log owned by a runner, with agents as nodes that read and append to it. That is close to an event-sourcing design: sessions, memory generation, evaluation and tracing are all derived views of the same event stream.

### 3.3 A2A's design

All from the v1.0 specification [23] unless marked.

- **Discovery: the Agent Card.** A JSON document describing an agent, served at `https://{server_domain}/.well-known/agent-card.json` (registered as a well-known URI), or found through registries or direct configuration. It declares the provider, skills, capabilities (`streaming`, `pushNotifications`, `extendedAgentCard`), the interfaces and protocol bindings it supports, security schemes, and optional extensions. An authenticated client can fetch an **extended Agent Card** with more detail. v1.0 adds **signed Agent Cards** (canonicalisation and signature verification, section 8.4).
- **Core objects.** A **Task** has `id`, `contextId`, `status`, `artifacts`, `history` and `metadata`. A **Message** has a role (`ROLE_USER` or `ROLE_AGENT`) and **Parts**; v1.0 merged the old TextPart, FilePart and DataPart into a single Part type [24]. Outputs go in **Artifacts**, which are made of Parts; messages "SHOULD NOT be used to deliver task outputs".
- **Operations:** `SendMessage`, `SendStreamingMessage`, `GetTask`, `ListTasks`, `CancelTask`, `SubscribeToTask`, push-notification config create/get/list/delete, and `GetExtendedAgentCard`.
- **Transports (protocol bindings):** JSON-RPC 2.0 over HTTP(S) with Server-Sent Events for streaming; gRPC; and HTTP+JSON/REST; plus custom bindings. "All protocol bindings MUST provide functionally equivalent representations" of the data model. Media type `application/a2a+json`; headers `A2A-Version` and `A2A-Extensions`.
- **Push notifications:** the server POSTs the same `StreamResponse` payloads to a client webhook, for tasks that outlive a connection.
- **Security:** schemes declared in the card: API key, HTTP auth, OAuth 2.0 (authorisation code, client credentials, device code), OpenID Connect and mutual TLS. v1.0 removed the implicit and password OAuth flows [24]. Servers "MUST NOT reveal the existence of resources the client is not authorized to access".
- **Errors:** v1.0 uses `google.rpc.Status` instead of RFC 9457 problem details [24].

Task lifecycle:

```mermaid
stateDiagram-v2
    [*] --> SUBMITTED
    SUBMITTED --> WORKING
    WORKING --> INPUT_REQUIRED
    INPUT_REQUIRED --> WORKING
    WORKING --> AUTH_REQUIRED
    AUTH_REQUIRED --> WORKING
    SUBMITTED --> REJECTED
    WORKING --> COMPLETED
    WORKING --> FAILED
    WORKING --> CANCELED
    COMPLETED --> [*]
    FAILED --> [*]
    CANCELED --> [*]
    REJECTED --> [*]
```

The spec names the states `TASK_STATE_SUBMITTED`, `..._WORKING`, `..._INPUT_REQUIRED`, `..._AUTH_REQUIRED`, `..._COMPLETED`, `..._FAILED`, `..._CANCELED` and `..._REJECTED` (plus `UNSPECIFIED`); COMPLETED, FAILED, CANCELED and REJECTED are terminal, and INPUT_REQUIRED and AUTH_REQUIRED are "interrupted" states [23]. The transitions drawn above are the natural reading of those definitions, not a diagram copied from the spec.

*Interpretation:* A2A treats a remote agent as an opaque, possibly slow service with its own task state, not as a function call. That is the difference from MCP, where the caller sees a tool with a schema. On Google's platform the two meet in Agent Registry, which indexes both agents and MCP servers [12].

---

## 4. Google's strategy, from its own sources

### 4.1 What Google has said

- **"Full stack" and the platform as the successor to Vertex AI.** The Agent Platform is "the new standard for enterprise agent development", and all Vertex AI work now ships through it [2].
- **"We've officially entered the agentic era."** (Next '26 recap, April 2026) [1].
- **One agent for work, many models.** Kurian, October 2026: "You give it objectives, not instructions. You delegate an outcome and come back to finished work"; the Gemini agent orchestrates "across our Gemini family of models and Claude models from Anthropic today, and other leading private and open models in the future" [33].
- **Enterprise first, then consumers.** Pichai, Q3 2026: "We focused first on getting these agentic experiences right with the Gemini agent for enterprise because the bar for security, safety, and governance is extremely high. As a next step, we're bringing these features to Search", and then to the Gemini app [58]. He repeated "We started with enterprise" on 9 December 2026 [34].
- **Open protocols, handed to neutral bodies.** A2A went to the Linux Foundation (June 2025) [21]; AP2 to the FIDO Alliance (April 2026) [27]; ADK, Genkit, Gemini CLI and MCP Toolbox are Apache-2.0 [17].
- **Governance as the selling point.** Identity, registry, gateway, anomaly and threat detection are presented as what enterprises need to run agents safely [2], [3], [33].
- **Custom silicon for inference.** TPU 8i is pitched for low-latency inference and post-training of agents [56], [1].

### 4.2 Numbers Google has published

| Figure | Date | Source |
|---|---|---|
| 1.3 quadrillion monthly tokens across surfaces; 7 billion tokens per minute via direct API | Q3 2025 | [57] |
| Cloud backlog $155 billion, up 46% quarter on quarter | Q3 2025 | [57] |
| Gemini Enterprise: 2 million subscribers across 700 companies | Q3 2025 | [57] |
| Over 6 trillion tokens per month through ADK | April 2026 | [2] |
| First-party model APIs at nearly 32 billion tokens per minute, over 4x a year earlier | Q3 2026 | [58] |
| "Google Cloud revenues grew 103%" | Q3 2026 | [58] |
| Gemini app at one billion users | Q3 2026 | [58] |
| Nearly 90% of the Fortune 100 use Gemini; over 100 million seats sold for knowledge work | December 2026 | [34] |
| Antigravity daily active users up over 60% | December 2026 | [34] |

### 4.3 Interpretation (mine, not Google's)

- **Vertical integration is the bet.** Google is the only vendor in this research set that owns every layer in the diagram: chips, frontier models, a cloud runtime, protocols, developer tools, a productivity suite and a search engine with a billion-user assistant on top. Its message to enterprises is that the pieces are designed together.
- **But it hedges at the model layer.** Claude models sit in Model Garden [2], and the Gemini agent now routes to Claude and soon OpenAI models [33], [34]. Google seems to want to win the *platform and governance* layer even when a customer prefers a rival model.
- **Open protocols where it needs allies, managed services where it earns money.** The protocols (A2A, AP2) and frameworks (ADK) are open and donated; the runtime, memory, governance and evaluation are paid Google Cloud services. This mirrors how Google handled Kubernetes (open project, managed GKE).
- **Consolidation and pruning.** 2026 saw Vertex AI folded into the Agent Platform, Agentspace into Gemini Enterprise and then Gemini for business, Gemini CLI and Code Assist for individuals moved to Antigravity, Jules wound down, Firebase Studio closed to new users, and Mariner reportedly ended [2], [30], [49], [50], [55], [61]. Coding effort has converged on Antigravity, and "general assistant" effort on the single Gemini agent.
- **Risk for learners:** names and APIs churn quickly. Tutorials from 2025 that say "Vertex AI Agent Engine" still mostly apply, but under new names.

---

## 5. For someone specialising in search

Google's agents lean heavily on retrieval, and several pieces are directly comparable with Lucene and OpenSearch work.

| Piece | What it is | Why it matters to a search specialist | Source |
|---|---|---|---|
| **Grounding with Google Search** | A `google_search` tool: the model decides whether to search, writes one or more queries, runs them and cites results (`url_citation` spans with start and end indexes) | Query generation is done by the model, not the user. For Gemini 3 and newer it is billed per query the model runs: 5,000 free per month, then $14 per 1,000, counting uncited queries too | [60] |
| **Agent Search** (formerly Vertex AI Search) | "a Google Search quality information retrieval and answer generation system" over your enterprise data; GA | An out-of-the-box RAG pipeline handling "ETL, OCR, chunking, embedding, indexing, storing... information retrieval, and summarization", plus site search widgets and read-only connectors (Jira, Confluence, Salesforce) | [59] |
| **Ranking API, grounded generation API, check grounding API** | The parts of Agent Search exposed separately for do-it-yourself RAG | A re-ranker and a grounding checker you can put behind your own retriever, for example an OpenSearch index | [59] |
| **Vector Search, RAG Engine** | Vector index and managed RAG components listed under Build | Google's managed counterpart to OpenSearch's k-NN and neural search | [5] |
| **File Search tool** | A tool available to the Deep Research agent | Hosted retrieval over uploaded files, inside an agent loop | [44] |
| **Memory Bank retrieval** | Similarity search over extracted memories, scoped per user | A small, personal retrieval index with LLM-based write-time consolidation, a useful contrast with append-only indexing | [8] |
| **Knowledge Catalog** | Gemini tags and connects enterprise data; Google claims answers nearly 4x more accurate with up to 75% less token use when enabled | Metadata enrichment as a retrieval-quality lever | [1], [34] |
| **MCP Toolbox for Databases** | Supports Elasticsearch among its sources | The nearest Google-maintained bridge to a Lucene-based engine; OpenSearch is not named in its list | [53] |
| **AI Mode in Search** | Queries "on average three times longer than traditional searches"; one in five use voice, images or documents | Evidence of the shift from keyword queries to long, agent-like requests | [58] |

*Interpretation:* the pattern across these is that retrieval becomes a tool an agent calls many times per task, with the agent writing the queries. That changes what matters in a search engine: latency per call, cost per query, citation spans, and recall on long natural-language queries, more than ranking for a person scanning ten blue links.

---

## Loose ends

Unverified, conflicting or likely to go stale. None of these is stated as fact in the body.

1. **Current platform name.** The product page says "Gemini platform", the docs mix "Gemini platform", "Agent Platform", "Google Agent Platform" and "Gemini Enterprise Agent Platform", and secondary sources report a November 2026 shortening. I found no Google announcement of a rename after April 2026.
2. **Gemini for business vs Gemini Enterprise.** Release notes confirm the app and Notebook renames (November and December 2026), and the product page is branded "Gemini for business", but I found no Google post announcing the product rename itself. Edition and billing names may still say Gemini Enterprise.
3. **Gemini 4 Argon dates.** The changelog says Argon went GA on 13 October 2026 and was deprecated on 15 December 2026 with routing to Carbon. A secondary source dated the announcement 30 September. The fetched Carbon post was summarised as calling Argon "launched more recently", which contradicts the dates; not re-checked against the raw page.
4. **Gemini 4 Carbon timing.** Pichai's Q3 2026 remarks (28 October) say Carbon was "announced today"; the GA post is 10 November. Both may be right (announcement to cyber defenders, then general release).
5. **Project Mariner.** The shutdown on 4 May 2026 comes from secondary reports (Android Authority, TechSpot, Gigazine) quoting the Labs landing page. The landing page fetched on 18 December showed no text beyond the title.
6. **Firebase Studio.** The docs say new sign-ups are closed and link a migration guide, but I did not confirm the date or the migration target (Antigravity or AI Studio were not named).
7. **Gemini Code Assist Standard and Enterprise.** "Subject to a separate deprecation schedule"; I did not read that schedule.
8. **Statuses not stated in primary docs:** Sessions, Agent Registry, Agent Gateway, Agent Evaluation, Agent Observability, Agent Studio, Skill Registry, RAG Engine and Vector Search. The July 2026 post groups some with "newly generally available features" without labelling each.
9. **Memory Bank deletion behaviour** ("deleting the Agent Runtime instance also deletes built-in Memory Bank memories") came from a search snippet of the docs, not a page I read in full.
10. **A2A founding members.** Google's post lists seven; the Linux Foundation release has no formal list. A secondary source said Microsoft was not a founding member. A claim that "A2A v1.0 [is] in production at 150 organisations" (secondary, Next '26 coverage) was not verified.
11. **Agent Runtime figures** ("sub-second cold starts", "up to 7 days") are vendor claims, not measured here.
12. **Consumer Gemini Deep Research** in the Gemini app was not re-checked; only the API agent and the Gemini Enterprise agent are covered.
13. **Antigravity licensing.** The site does not say whether the Antigravity CLI or SDK are open source.
14. **AP2 status.** v0.2 is the latest; secondary sources say it remains pre-1.0 with no GA. Not checked on the FIDO working-group pages.
15. **Gemini Enterprise "formerly Agentspace" in October 2025** is confirmed by release notes; the October 2025 launch blog itself does not mention Agentspace.
16. **Cloud Next 2026 secondary claims** not verified: a "vetted catalog of 70+ pre-built agents" from partners, Workspace Studio as a no-code builder, and TPU 8i being "designed to run millions of concurrent agents".
17. **Search budget.** The web search allowance ran out partway through; Gemini Code Assist's current enterprise features and Google's Q2 2026 earnings remarks were not researched.
18. **Everything here is a December 2026 snapshot.** Model names, prices and statuses changed monthly through 2026.

---

## References

All fetched on 18 December 2026.

1. Google, "7 highlights and announcements from Google Cloud Next '26", 24 April 2026. https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-next-26-recap/
2. Google Cloud blog, "Introducing Gemini Enterprise Agent Platform", Michael Gerstenhaber and Michael Bachman, 22 April 2026. https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform
3. Google Cloud blog, "What's new in Gemini Enterprise Agent Platform", 30 July 2026. https://cloud.google.com/blog/products/ai-machine-learning/whats-new-in-gemini-enterprise-agent-platform
4. Google Cloud, product page "Gemini platform and APIs for enterprise builders". https://cloud.google.com/products/agent-builder
5. Google Cloud docs, "Build, scale, govern, and optimize with the Gemini platform". https://docs.cloud.google.com/gemini/platform
6. Google Cloud docs, "Scale your agents". https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale
7. Google Cloud docs, "Deploy an agent". https://docs.cloud.google.com/gemini/platform/scale/runtime/deploy-an-agent.md.txt
8. Google Cloud docs, "Memory Bank". https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/memory-bank
9. Google Cloud docs, "Agent Platform Sessions". https://docs.cloud.google.com/gemini/platform/scale/sessions.md.txt
10. Google Cloud docs, "Agent evaluation". https://docs.cloud.google.com/gemini/platform/optimize/evaluation/agent-evaluation.md.txt
11. Google Cloud docs, "Observability overview". https://docs.cloud.google.com/gemini/platform/optimize/observability.md.txt
12. Google Cloud docs, "Agents overview". https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents
13. Google Cloud docs, "Agent Garden". https://docs.cloud.google.com/gemini/platform/build/agent-garden.md.txt
14. Google Cloud docs, "Managed Agents API". https://docs.cloud.google.com/gemini/platform/build/managed-agents.md.txt
15. Agent Development Kit documentation. https://adk.dev/
16. GitHub, google/adk-docs. https://github.com/google/adk-docs
17. GitHub API, repository and latest-release metadata read on 18 December 2026 for: https://github.com/google/adk-python, https://github.com/google/adk-js, https://github.com/google/adk-go, https://github.com/google/adk-java, https://github.com/google/adk-kotlin, https://github.com/a2aproject/A2A, https://github.com/google-agentic-commerce/AP2, https://github.com/google-gemini/gemini-cli, https://github.com/googleapis/mcp-toolbox, https://github.com/firebase/genkit
18. ADK documentation, "Memory". https://adk.dev/sessions/memory/
19. Google Developers blog, launch post for the Agent Development Kit, 9 April 2025. https://developers.googleblog.com/en/agent-development-kit-easy-to-build-multi-agent-applications/
20. Google Developers blog, launch post for the Agent2Agent protocol ("A2A: a new era of agent interoperability"), 9 April 2025. https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/
21. Google Developers blog, "Google Cloud donates A2A to Linux Foundation", 23 June 2025. https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/
22. Linux Foundation, "Linux Foundation Launches the Agent2Agent Protocol Project", 23 June 2025. https://linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents
23. A2A Protocol Specification, latest (v1.0). https://a2a-protocol.org/latest/specification/
24. A2A, "What's new in v1.0". https://a2a-protocol.org/latest/whats-new-v1/
25. GitHub, a2aproject/A2A releases. https://github.com/a2aproject/A2A/releases
26. Google Cloud blog, announcement of the Agent Payments Protocol (AP2), 16 September 2025. https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol
27. FIDO Alliance, "Google donates Agent Payments Protocol to FIDO Alliance", 29 April 2026. https://fidoalliance.org/google-donates-agent-payments-protocol-to-fido-alliance/
28. GitHub, google-agentic-commerce/AP2. https://github.com/google-agentic-commerce/AP2
29. Google Cloud blog, "Introducing Gemini Enterprise", 9 October 2025. https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise
30. Google Cloud docs, Gemini Enterprise release notes (entries of 9 October 2025, 12 November 2026, 8 December 2026). https://docs.cloud.google.com/agentspace/docs/release-notes
31. Google Cloud, "Gemini for business" product page. https://cloud.google.com/gemini-enterprise
32. Google Cloud, "Gemini for business frequently asked questions". https://cloud.google.com/gemini-enterprise/faq
33. Google Cloud blog, "Gemini at Work 2026: Introducing Gemini agent", Thomas Kurian, 8 October 2026. https://cloud.google.com/blog/products/ai-machine-learning/welcome-to-gemini-at-work-2026
34. Google, "Gemini agent for business expands globally", Sundar Pichai, 9 December 2026. https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/
35. Google AI Studio, Gemini API changelog. https://aistudio.google.com/docs/changelog
36. Google AI Studio, Gemini API models. https://aistudio.google.com/docs/models
37. Google, "Gemini 4 Argon: Built to solve your hardest problems", 13 October 2026. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/
38. Google, "Gemini 4 Carbon is now available", 10 November 2026. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/
39. Google, "Introducing Gemini 4 Hydrogen for Agentic Workflows", 12 November 2026. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/
40. Google, "Introducing Gemini 4 Neon", 18 November 2026. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
41. Google DeepMind, "Models". https://deepmind.google/models/
42. Google AI Studio docs, "Computer Use". https://aistudio.google.com/docs/computer-use
43. Google, announcement of the Gemini 2.5 Computer Use model, 7 October 2025. https://blog.google/technology/google-deepmind/gemini-computer-use-model/
44. Google AI Studio docs, "Deep Research". https://aistudio.google.com/docs/deep-research
45. Google Developers blog, "Build with Google Antigravity, our new agentic development platform", 20 November 2025. https://developers.googleblog.com/en/build-with-google-antigravity-our-new-agentic-development-platform/
46. Google, "Building the agentic future: Developer highlights from I/O 2026", May 2026. https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-developer-highlights/
47. Google Antigravity site. https://antigravity.google/
48. GitHub, google-gemini/gemini-cli README. https://github.com/google-gemini/gemini-cli
49. Google for Developers, "Gemini Code Assist for individuals deprecation". https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals
50. Jules changelog, "Jules Turndown", 29 October 2026. https://jules.google/docs/changelog
51. Google Cloud blog, "50+ fully managed MCP servers now available for Google Cloud services", 29 April 2026. https://cloud.google.com/blog/products/ai-machine-learning/google-managed-mcp-servers-are-available-for-everyone
52. Google Cloud docs, MCP "Supported products". https://docs.cloud.google.com/mcp/supported-products
53. GitHub, googleapis/mcp-toolbox (formerly genai-toolbox). https://github.com/googleapis/mcp-toolbox
54. Genkit. https://genkit.dev/
55. Firebase docs, "Firebase Studio". https://firebase.google.com/docs/studio
56. Google Cloud, "Tensor Processing Units". https://cloud.google.com/tpu
57. Google, Sundar Pichai's remarks on Q3 2025 earnings, 29 October 2025. https://blog.google/inside-google/message-ceo/alphabet-earnings-q3-2025/
58. Google, Sundar Pichai's remarks on Q3 2026 earnings, 28 October 2026. https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/
59. Google Cloud, "Agent Search on Gemini platform (formerly Vertex AI Search)". https://cloud.google.com/enterprise-search
60. Google AI Studio docs, "Grounding with Google Search". https://aistudio.google.com/docs/google-search
61. Secondary: Android Authority, report on the Project Mariner shutdown, May 2026. https://androidauthority.com/google-project-mariner-shutdown-3664323/
