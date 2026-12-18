# Microsoft agentic AI: the offering, how it works, and the strategy behind it

What Microsoft, GitHub included, sells and gives away for building and running AI agents, how its two main developer pieces work inside, and what the company's own statements say about where it is going.

Other documents in this set cover the general landscape of frameworks and protocols ([2](02-landscape-frameworks-protocols-assistants.md)), coding agents ([1](01-landscape-coding-agents.md)), agent architecture in general ([3](03-architecture.md)), AWS ([6](06-aws-agentic-ai.md)) and Google ([7](07-google-agentic-ai.md)). This one goes deep on Microsoft only.

## How this was checked

- **Date:** 2026-12-18.
- **Method:** every claim was checked against a source fetched on that date. Primary sources were preferred: Microsoft Learn pages (whose "updated" date is given where it matters), Microsoft, Azure, GitHub and Foundry blogs, the Ignite 2026 Book of News, the partners' own announcements, and the GitHub repositories themselves, read with `gh api` for licence, archive status and latest release. InfoQ was used as a secondary source in a few places, and each such place says so.
- **What was not done:** nothing was installed or run. No pricing was checked beyond the list prices quoted in announcements. Earnings-call transcripts were not fetched (the web search budget for the session ran out before they were reached), so the strategy section rests on keynote and partnership posts, not on earnings calls.
- **Status words:** "GA" means generally available, "preview" means public preview unless it says private. Microsoft renames things often; where a product has had several names, the current one is used and the old ones are given once.
- Anything that could not be confirmed, conflicts between sources, or is likely to go stale soon is listed under [Loose ends](#loose-ends).

## Contents

1. [The map in layers](#1-the-map-in-layers)
2. [The products one by one](#2-the-products-one-by-one)
3. [Inside Foundry Agent Service and Agent Framework](#3-inside-foundry-agent-service-and-agent-framework)
4. [OpenAI, Anthropic and the strategy](#4-openai-anthropic-and-the-strategy)
5. [Links to search](#5-links-to-search)
6. [References](#references)
7. [Loose ends](#loose-ends)

---

## 1. The map in layers

Microsoft's offering is wide, and most of it is renamed at least once a year. It helps to sort it into five layers, from the bottom up. This layering is this document's own, not Microsoft's.

| Layer | What sits there | Open source? |
|---|---|---|
| Models and infrastructure | Azure compute, the Foundry model catalogue (OpenAI, Anthropic, open models, Microsoft's own MAI models), Foundry Local and Windows ML on devices | Catalogue and runtime are proprietary; some models have open weights |
| Build tools | Microsoft Agent Framework (successor to Semantic Kernel and AutoGen), Foundry SDKs, Foundry Toolkit for VS Code, Copilot Studio (low code), MCP servers | Agent Framework and the MCP servers are MIT; Copilot Studio is proprietary |
| Runtime and control plane | Foundry Agent Service, Durable Task extension, Entra Agent ID, Agent 365, Azure AI Gateway, Defender and Purview | Proprietary |
| Ready-made agents | Researcher and Analyst, Copilot Cowork, GitHub Copilot cloud agent, partner agents through Agent HQ | Proprietary |
| Assistants and surfaces | Microsoft 365 Copilot, GitHub Copilot in VS Code, the CLI and the desktop app, Windows (MCP on Windows) | Copilot Chat code for VS Code is MIT, inside `microsoft/vscode` |

```mermaid
flowchart TB
    subgraph S5["Assistants and surfaces"]
        M365["Microsoft 365 Copilot<br/>Chat, Cowork, Code, Autopilot"]
        GHC["GitHub Copilot<br/>VS Code, CLI, desktop app, github.com"]
        WIN["Windows<br/>on-device agent registry (MCP)"]
    end
    subgraph S4["Ready-made agents"]
        RA["Researcher and Analyst"]
        COW["Copilot Cowork"]
        CCA["Copilot cloud agent"]
        HQ["Agent HQ partner agents<br/>Claude, Codex"]
    end
    subgraph S3["Runtime and control plane"]
        FAS["Foundry Agent Service<br/>prompt, voice and hosted agents"]
        DUR["Durable Task extension"]
        A365["Agent 365<br/>registry and governance"]
        ENTRA["Entra Agent ID"]
    end
    subgraph S2["Build tools"]
        MAF["Microsoft Agent Framework<br/>.NET, Python, Go"]
        CS["Copilot Studio<br/>low code"]
        MCP["Microsoft MCP servers<br/>Azure MCP Server"]
        IQ["Microsoft IQ<br/>Work, Fabric, Foundry, Web IQ"]
    end
    subgraph S1["Models and infrastructure"]
        CAT["Foundry model catalogue<br/>OpenAI, Anthropic, open, MAI"]
        LOC["Foundry Local, Windows ML"]
        AZ["Azure compute"]
    end
    S5 --> S4 --> S3 --> S2 --> S1
    MAF --> FAS
    CS --> FAS
    FAS --> ENTRA
    ENTRA --> A365
    IQ --> FAS
```

Two cross-cutting pieces sit across these layers.

- **Microsoft IQ** is the knowledge layer: Work IQ (Microsoft 365 data), Fabric IQ (analytics data), Foundry IQ (built on Azure AI Search) and Web IQ (web grounding). The Ignite 2026 Book of News lists all four as GA [8].
- **Entra Agent ID plus Agent 365** is the identity and governance layer. Every agent gets a directory identity, and Agent 365 is the registry and control plane over them [13][14].

---

## 2. The products one by one

### 2.1 Summary table

Status is as of 2026-12-18. "Proprietary" means a commercial service with no published source.

| Product | What it is | Status (date) | Licence | Primary link |
|---|---|---|---|---|
| Microsoft Foundry | Azure's platform for models, agents and tools; renamed from Azure AI Foundry at Ignite 2025 | GA | Proprietary | [2][7] |
| Foundry Agent Service | Managed runtime for agents | GA 16 Mar 2026; hosted agents GA by Sep 2026 | Proprietary | [4][6][7] |
| Foundry model catalogue | OpenAI, Anthropic, open and MAI models, "more than 11,000" | GA | Proprietary service | [8] |
| Microsoft Agent Framework | SDK for agents and workflows, .NET and Python, Go in preview | 1.0 on 3 Apr 2026 | MIT | [17][27a] |
| Copilot Studio | Low-code agent builder | GA; features vary | Proprietary | [49][50][51] |
| Microsoft 365 Copilot: Researcher and Analyst | Deep-research and data-analysis agents in M365 Copilot | GA June 2025 | Proprietary | [45] |
| Copilot Cowork | Long-running work agent in M365 Copilot, built with Anthropic | GA 16 Jun 2026 | Proprietary | [11][48] |
| Agent 365 | Control plane and registry for agents | GA 1 May 2026 | Proprietary | [12][13] |
| Entra Agent ID | Directory identities for agents | GA (date not found); preview from May 2025 | Proprietary | [14][15][16] |
| Microsoft Foundry on Windows (was Windows AI Foundry) | Windows AI APIs, Foundry Local and Windows ML | Windows ML GA 23 Sep 2025; Foundry Local GA 9 Apr 2026 | Proprietary | [32][33][34] |
| MCP on Windows | On-device agent registry for MCP servers | Preview (announced Nov 2025) | Proprietary | [30][31] |
| NLWeb | Open project to put a natural-language and MCP interface on a website | No releases; last commit 11 Aug 2026 | MIT | [28][27f] |
| Azure MCP Server | MCP server for Azure resources, now in `microsoft/mcp` | Release line 4.0.0 is still tagged beta | MIT | [62][27g][27h] |
| GitHub Copilot cloud agent (was coding agent) | Asynchronous agent that works in GitHub Actions and opens pull requests | GA 25 Sep 2025 | Proprietary | [35][36] |
| Agent HQ and mission control | One place in GitHub to run and track agents from several vendors | Announced 28 Oct 2025; Claude and Codex in preview from 4 Feb 2026 | Proprietary | [37][38][39] |
| GitHub Copilot CLI | Terminal agent | GA 25 Feb 2026 | Proprietary | [40] |
| GitHub Copilot app | Desktop app for macOS, Windows and Linux | GA 17 Jun 2026 | Proprietary | [41] |
| VS Code agent features | Local, background, cloud and third-party agents in the editor | Mixed; cloud sessions experimental | Editor MIT | [44][27i] |
| Magentic-One | Research multi-agent system, built on AutoGen | Research release, Nov 2024 | Open source (licence not named on the page) | [29] |
| Magentic-UI, now MagenticLite | Experimental human-in-the-loop browser agent | v0.2.1, 21 May 2026 | MIT | [27e] |

### 2.2 Microsoft Foundry and its model catalogue

**What it is.** Foundry is Azure's platform for models, agents and AI tools. At Ignite 2025 (18 November 2025) Azure AI Foundry became Microsoft Foundry and Azure AI Services became Foundry Tools [2][3]. Ignite 2025 also brought the model router to GA and put Foundry IQ, hosted agents, multi-agent workflows, memory and the Foundry Control Plane (tracing, Entra Agent ID, Defender and Purview) into public preview [1].

**Models.** Microsoft's own announcement at Ignite 2025 said Foundry was the "only cloud" offering both OpenAI and Anthropic models, with Claude Sonnet 4.5, Opus 4.1 and Haiku 4.5 added [1]. The Ignite 2026 Book of News puts the catalogue at "more than 11,000 models", including OpenAI and Claude [8]. Claude in Foundry reached GA, hosted on Azure, in June 2026 [58][59]. Microsoft's own MAI models are in the catalogue as well: MAI-Thinking-1, MAI-Image-2.5, MAI-Transcribe-2 and MAI-Voice-2 went into preview at Build 2026 [5]. At Ignite 2026, MAI-Code-2 and MAI-Code-2-Flash became GA in GitHub (Flash is in private preview in Foundry), MAI-Image-2.7 entered preview, and Microsoft-Decision-1.1 became GA in Foundry, OpenRouter and Vercel [8]. Nadella's keynote also announced "MAI Licensed Weights", without detail in the post [10].

**Java.** For readers of this repo: the Foundry agents SDK has a Java package, `azure-ai-agents`, at 2.4.0 in the July–August 2026 recap [6]. Agent Framework itself has no Java version (see 2.3).

### 2.3 Microsoft Agent Framework

**What it is.** An open-source SDK for building agents and multi-agent workflows in .NET (`Microsoft.Agents.AI`) and Python (`agent-framework`) [17]. Microsoft calls it the "direct successor" to AutoGen and Semantic Kernel, combining AutoGen's agent abstractions with Semantic Kernel's enterprise features [18].

**Status.** Version 1.0 was announced on 3 April 2026 [17] (InfoQ dates it 2 April; see Loose ends). At 1.0, agents, connectors, middleware, memory and context providers, workflows, orchestrations, declarative YAML, MCP and A2A were stable, and DevUI, AG-UI, skills, the Copilot SDK and Claude SDK integrations, and the harness were in preview [17]. InfoQ reported the harness reaching GA in August 2026 [26]. Microsoft's own Build 2026 post had already said the harness, the orchestrations (Magentic-One included) and the Claude Agent SDK and GitHub Copilot SDK integrations were "now in stable release" [5]. The latest releases are `python-1.28.0` (15 Dec 2026) and `dotnet-1.29.0` (8 Dec 2026) [27a]. A Go SDK is in public preview in `microsoft/agent-framework-go`, at v0.4.0 (10 Dec 2026) [27b].

**Licence.** MIT for all three repositories [27a][27b].

**Model providers.** Foundry, Azure OpenAI, OpenAI, Anthropic, Amazon Bedrock, Gemini and Ollama [17].

**What happened to the predecessors.**

- **Semantic Kernel**'s README now opens "Semantic Kernel is now Microsoft Agent Framework!", but the repository is not archived and still releases (`python-1.48.0` on 8 Dec 2026) [27c].
- **AutoGen** is archived. Its README says "Project archived and no longer maintained", points to Agent Framework, and advises against production use [27d].

The overview page carries a useful warning in plain words: "If you can write a function to handle the task, do that instead of using an AI agent." [18]

The inside of the framework is in [section 3.2](#32-agent-framework).

### 2.4 Copilot Studio

**What it is.** The low-code builder for agents that run in Microsoft 365 Copilot, Teams and elsewhere.

**Status of the agent features.**

- Multi-agent orchestration went GA in March 2026, and computer-using agents and A2A in May 2026 [49][50]. These dates come from search-result snippets of those posts, not from a full read (see Loose ends).
- The 2 September 2026 post made the "GitHub Copilot harness", since renamed the Microsoft Copilot harness, GA. It also made Claude Sonnet 5 and GPT-5.5 Chat GA as primary models, and put connected agents, Work IQ and memory in preview [51].
- Since July 2026, according to a search snippet of the Learn "what's new" page, Copilot Studio creates an Entra Agent ID for each new agent (see Loose ends).

Copilot Studio offered Claude models from 24 September 2025 [46].

### 2.5 Microsoft 365 Copilot, Researcher, Analyst and Cowork

- **Researcher and Analyst** are reasoning agents inside Microsoft 365 Copilot, for multi-step research and for data analysis. Both reached GA in June 2025 [45]. On 24 September 2025 Claude Opus 4.1 became selectable in Researcher [46]. At that time the Anthropic models were hosted outside Microsoft-managed environments, according to Microsoft's support page [47].
- **Copilot Cowork** was announced on 9 March 2026 as built with Anthropic, starting in the Frontier research preview [11]. It reached GA on 16 June 2026 with usage-based billing [48].
- **Ignite 2026** brought a reframing. Nadella described Copilot as unifying Chat, Cowork, Code and Autopilot, "the new OS for work" [10]. The Book of News lists Autopilot rolling out through the Frontier programme, Copilot Code in Frontier with GA planned for December, Office in Copilot GA, and Copilot SDK 2.0 GA [8].

### 2.6 Agent 365 and Entra Agent ID

**Agent 365.** A control plane for agents: a registry, access control, monitoring and security across agents from Microsoft and others. It reached GA on 1 May 2026 at $15 per user per month. Microsoft 365 E7, the bundle that includes it, costs $99 per user per month [11][12].

The Ignite 2026 update [13] says:

- every agent connected to Agent 365 automatically gets an Entra Agent ID;
- the registry also covers local agents and "shadow" agents, meaning ones nobody registered;
- the Tools Registry and governance of plugins, skills and MCP servers are GA;
- MCP governance through Azure AI Gateway and LiteLLM is in preview, as is dynamic agent risk.

Nadella's keynote claims "over 50 million agents in Agent 365" [10]. That is Microsoft's own figure and was not checked.

**Entra Agent ID.** Gives agents their own identities in Microsoft Entra, the directory behind Azure and Microsoft 365. It was first shown at Build in May 2025 [15], and the Learn "what's new" page (updated 2026-12-09) treats it as GA [14]. The concepts page [16] describes:

- agent identity blueprints, a parent–child model where one blueprint creates many agent identities;
- OAuth 2.0 flows, plus MCP and A2A support;
- third-party agents (Amazon Bedrock and n8n are named) joining through a sidecar SDK or workload identity federation.

Some of the security features need Microsoft 365 E7 [16]. Items still in preview include dynamic agent risk, authentication for local agents through a PKCE public client, and Client ID Metadata Documents (CIMD) for MCP clients [14]. At Ignite 2026, Agent ID for local agents (GitHub Copilot CLI and Claude Code are named) and an MCP Firewall entered preview, and the Microsoft MCP Server for Enterprise became GA [8].

### 2.7 Windows: Microsoft Foundry on Windows and MCP on Windows

- **Microsoft Foundry on Windows**, formerly Windows AI Foundry, groups three things: the Windows AI APIs, Foundry Local and Windows ML [32]. Windows ML reached GA on 23 September 2025 [33], and Foundry Local, which runs models on the device, reached GA on 9 April 2026 on Windows, Linux and macOS [34].
- **MCP on Windows** provides the Windows On-device Agent Registry (ODR). Through it, agents discover MCP servers from local apps and remote servers [31]. Each MCP server runs "contained in a separate environment" by default, users and IT admins control access per agent through Settings and Intune, and interactions are logged. File Explorer ships as a built-in MCP connector [31]. It was announced in public preview at Ignite 2025 [30], and the Learn page (updated 2026-06-04) still carries the prerelease notice [31].
- **Defender runtime protection for local agents on Windows** became GA at Ignite 2026 [8].

### 2.8 NLWeb

NLWeb, introduced by R.V. Guha, is an open project for giving a website a natural-language, conversational interface [28]. The repository is MIT-licensed, has no tagged releases, and its last push was on 11 August 2026 [27f]. Activity has slowed (see Loose ends).

### 2.9 Azure MCP Server and the Microsoft MCP catalogue

The Azure MCP Server exposes Azure resources as MCP tools, authenticates with Entra ID through the Azure Identity library, and works with clients such as GitHub Copilot agent mode, Claude Code and Google Antigravity [62]. Microsoft's docs say the local server is "intended strictly for developer use within your organization" [62]. The original `Azure/azure-mcp` repository is archived; development moved to `microsoft/mcp`, described as a "Catalog of official Microsoft MCP server implementations", under MIT [27g][27h]. Its latest tag is `Azure.Mcp.Server-4.0.0-beta.14` (17 Dec 2026) [27h].

### 2.10 GitHub Copilot: agent mode, cloud agent, Agent HQ and mission control

- **Cloud agent.** The Copilot coding agent reached GA on 25 September 2025 [35] and has since been renamed the Copilot cloud agent [36]. It works asynchronously in a GitHub Actions environment and opens pull requests. A session can run for up to 59 minutes, it supports MCP servers, and its network goes through a firewall with allowlists [36].
- **Agent HQ and mission control.** Both were announced at Universe 2025 on 28 October 2025 [37]. Agent HQ lets agents from Anthropic, OpenAI, Google, Cognition and xAI run inside GitHub, and mission control is the one place to assign and track them [37]. Claude and Codex arrived on Agent HQ in public preview on 4 February 2026 for Copilot Pro+ and Enterprise, at one premium request per session [38], and reached Business and Pro on 26 February 2026 [39].
- **Copilot CLI** reached GA on 25 February 2026 [40]. The **GitHub Copilot app**, a desktop app for macOS, Windows and Linux, reached GA on 17 June 2026 [41]. The **connected cloud experience**, for continuing sessions across devices, reached GA on 28 October 2026, with sandbox billing from 23 November 2026 [42].
- **Universe 2026** ran on 28–29 October 2026 [43]. It announced Copilot Fusion (routing across several models), Copilot projects, session continuity, Copilot automations and a "Max" tier of code review. Enterprise customers now get all Copilot features without a separate subscription and pay for AI credits [43]. The post adds two infrastructure facts: GitHub's move to multi-region Azure is expected to finish "early next year", and this year GitHub has added 4 million CPU cores, 160 PB of storage and 50 Tb/s of network capacity [43].

### 2.11 VS Code agent features

The VS Code docs (dated 15 Dec 2026) describe these agent features [44]:

- local agents in the Chat view;
- an Agents window for parallel sessions across repositories, worktrees and remote hosts;
- cloud sessions on managed compute, marked experimental;
- cloud automations in preview, and local automations that run on a schedule;
- continuity of sessions across VS Code, Copilot CLI, GitHub.com and GitHub Mobile;
- a choice of agent harness: Copilot, Claude or Codex;
- customisation through custom agents, skills, plugins and project instructions, with MCP servers for tools;
- subagents.

The Copilot Chat extension's separate repository is archived, and its code now lives inside `microsoft/vscode` under MIT [27i].

### 2.12 Magentic-One and Magentic-UI

**Magentic-One** (Microsoft Research, 4 November 2024) is a generalist multi-agent system built on AutoGen [29]. An Orchestrator keeps a task ledger (facts, guesses and plan) and a progress ledger (current status and which agent is next), and directs four agents [29]:

- WebSurfer controls a browser;
- FileSurfer navigates local files;
- Coder writes and analyses code;
- ComputerTerminal runs programs.

The pattern survives as the "Magentic" orchestration in Agent Framework [19].

**Magentic-UI** is an MIT-licensed, human-in-the-loop browser agent. Its repository now describes itself as "MagenticLite ... the next generation of Magentic-UI" from Microsoft AI Frontiers [27e]. It uses an orchestrator model (MagenticBrain), the Fara browser-use model and a VM sandbox, is marked experimental, and its latest release is v0.2.1 (21 May 2026) [27e].

### 2.13 Ignite 2026 in one list

Ignite 2026 ran from 17 to 20 November 2026 in San Francisco [8]. The agent-related items, from the Book of News [8] unless marked:

- Foundry Agent Service, including its managed runtime: GA.
- Foundry multi-turn evaluation and production insights: GA. Agent optimizer: GA according to the Book of News, but preview on the Learn page [7] (see Loose ends).
- Microsoft IQ (Work, Fabric, Foundry and Web IQ): GA. Foundry IQ knowledge graphs and the Microsoft-Retriever-1 model: preview.
- Azure AI Gateway: GA.
- Entra Agent ID for local agents and the MCP Firewall: preview. Microsoft MCP Server for Enterprise: GA.
- Copilot: Autopilot (Frontier), Copilot Workspaces (Frontier), Copilot Code (Frontier, GA planned for December), Copilot SDK 2.0 (GA).
- Work IQ: "planned OpenAI and Anthropic integrations coming soon".
- GPT-6.2 Astra and Sol GA in Foundry. This comes only via InfoQ's recap [9], which links a Microsoft Tech Community post not read here.

---

## 3. Inside Foundry Agent Service and Agent Framework

The two pieces fit together like this. Agent Framework is the library you write an agent with. Foundry Agent Service is a managed place to run it, or, for simple agents, a place to define one without writing code to host it. You can use either without the other.

### 3.1 Foundry Agent Service

#### Components

According to the overview page (updated 2026-12-16) [7], the service is built from these parts:

| Component | Job |
|---|---|
| Agent Runtime | Hosts prompt agents and hosted agents; manages conversations, tool calls and lifecycle |
| Toolboxes | One managed MCP endpoint that bundles the tools an agent may use |
| Models | Any model deployed in Foundry |
| Observability | Tracing, evaluation and monitoring |
| Agent optimizer (preview) | Tunes an agent's configuration against evaluations |
| Identity and security | An Entra identity per agent, network isolation, content safety |
| Publishing | Ships an agent to Teams, Microsoft 365 Copilot and the Entra Agent Registry |

```mermaid
flowchart LR
    Client["App or user"] -->|"Responses API"| RT["Agent Runtime"]
    subgraph FAS["Foundry Agent Service"]
        RT --> PA["Prompt agent<br/>declared: model + instructions + tools"]
        RT --> HA["Hosted agent<br/>your container or .zip<br/>VM-isolated session"]
        PA --> TB["Toolbox<br/>one managed MCP endpoint"]
        HA --> TB
        RT --> ST["Conversation state<br/>optionally your own Cosmos DB"]
    end
    TB --> BT["Built-in tools<br/>web search, file search, code interpreter,<br/>memory, OpenAPI, SharePoint, Work IQ, Fabric IQ"]
    TB --> EXT["Your MCP servers<br/>and A2A agents"]
    PA --> M["Foundry model"]
    HA --> M
    RT -.->|"traces"| AI["Application Insights<br/>OpenTelemetry"]
    RT -.->|"identity"| E["Entra Agent ID"]
```

#### Three kinds of agent, plus ephemeral ones

The service runs three kinds of agent [7]:

- **Prompt agents** are declared rather than coded: a model, instructions and tools. The Microsoft Copilot harness can be chosen to run them (preview).
- **Voice-based prompt agents** are prompt agents you talk to. They are GA, with some features still in preview.
- **Hosted agents** are your own code, written with Agent Framework, LangGraph, the OpenAI Agents SDK, the Claude Agent SDK, the Copilot SDK or anything else. You ship the code as a container or a .zip. Each hosted agent gets its own Entra identity and session-level state persistence, and each session runs in a VM-isolated sandbox.

There are also **ephemeral agents**, which call the Responses API directly without a stored agent definition [7].

Hosted agents entered preview in April 2026. At Build (2 June 2026) they were "expected to reach general availability by early July 2026" [5]. The September recap lists Hosted Agents, Hosted Agents with Voice Live and Toolboxes as GA [6].

#### Conversations and state

The service went GA on 16 March 2026 rebuilt on the OpenAI Responses API. You get a client with `AIProjectClient` and `get_openai_client()`, and then use Responses calls [4]. The Agent Runtime keeps conversations, and you can bring your own Azure Cosmos DB account to store conversation state [7]. Hosted agents persist state at the session level [7]. Agent memory (long-term memory across sessions) entered public preview at Build 2026 [5], and memory is now listed among the built-in tools [7].

The earlier, pre-GA version of the service used an Assistants-style model of threads, messages and runs. That history was not re-checked against a source for this document (see Loose ends).

#### Tools

Built-in tools, according to the overview [7]:

- web search;
- file search;
- code interpreter;
- memory;
- function calling;
- OpenAPI;
- MCP;
- SharePoint;
- Work IQ;
- Fabric IQ.

A **toolbox** bundles an agent's tools behind one managed MCP endpoint [7]. Toolboxes entered preview at Build 2026 [5] and reached GA by September [6]. The same recap put agent skills and tool search into public preview [6].

MCP servers can be authenticated in four ways [4]:

- a key;
- the agent's Entra identity;
- a managed identity;
- OAuth passthrough.

#### Protocols

The service speaks two agent-to-agent protocols and offers three publishing protocols [7]:

- **Agent-to-agent:** "A2A v1.0 is generally available, and v0.3 remains in preview."
- **Publishing:** OpenResponses, Activity and Invocations.

#### Network isolation, identity and governance

- **Network.** You can bring your own virtual network (BYO VNet), which covers the hosted-agent sandbox [4][7].
- **Identity.** Each agent has an Entra agent identity, and it can use that identity to call tools [4][7].
- **Governance.** Governance is spread across Foundry's control plane and Agent 365. Tracing, Entra Agent ID, Defender and Purview make up the Foundry Control Plane [1], and Agent 365 is the cross-vendor registry and policy layer [13].

#### Observability

Traces go to Application Insights [4]. Observability for agents built with any framework, not only Microsoft's, entered preview at Build 2026 [5].

### 3.2 Agent Framework

#### Four areas

The overview page (updated 2026-10-28) [18] divides the framework into four areas:

- **Agents:** an LLM plus tools in a loop.
- **The Harness Agent:** a ready-made, long-running agent loop.
- **Workflows:** graphs that connect agents and plain functions.
- **Integrations:** model providers, MCP, A2A and hosting.

An agent is assembled from these building blocks [18]:

- an **agent session**, which holds conversation state;
- **context providers**, which supply memory;
- **middleware**, which intercepts calls;
- **MCP clients**, which supply tools.

#### Workflows: executors, edges and supersteps

A workflow is a directed graph [20]:

- **Executors** are the nodes: an agent or plain code.
- **Edges** carry typed messages between executors. They can be conditional, and they support fan-out and fan-in.
- **Events** report progress to the caller.
- **Shared state** is visible to every executor.

The graph is built with a `WorkflowBuilder`. Python also has an experimental functional `@workflow` API [20]. A workflow can be wrapped as an agent with `AsAIAgent()` in .NET or `.as_agent()` in Python, so a whole graph can sit wherever a single agent could [20].

Execution proceeds in **supersteps**, and checkpoints are taken at the end of each one [20][21]. In each superstep, every executor with pending messages runs; their outputs become the next superstep's messages. This is the same bulk-synchronous model as Pregel. That comparison is this document's interpretation, not Microsoft's wording.

```mermaid
sequenceDiagram
    participant R as Workflow runner
    participant A as Executor A
    participant B as Executor B
    participant C as Executor C
    participant S as Checkpoint store
    R->>A: superstep 1: deliver input
    A-->>R: messages for B and C (fan-out)
    R->>S: checkpoint (executor state, pending messages, shared state)
    par superstep 2
        R->>B: deliver
        R->>C: deliver
    end
    B-->>R: message for A
    C-->>R: request for human input
    R->>S: checkpoint (includes pending request)
    Note over R,S: process can stop here and resume later from the checkpoint
```

#### Checkpoints and durable execution

**What a checkpoint holds.** According to the checkpoints page (updated 2026-12-15) [21], a checkpoint captures:

- each executor's state;
- pending messages;
- pending requests and responses;
- shared state.

**Where it is stored.** Python ships in-memory, file and Cosmos DB storage [21].

**Resuming.** To resume a workflow, or rehydrate it in a new process, you need the same graph topology and the same executor IDs [21].

**Security.** Python checkpoints are pickled and read back through a restricted unpickler, and the docs warn: "Checkpoint storage is a trust boundary." [21]

**The Durable Task extension.** This goes further. It runs agents and workflows on the Durable Task framework, with durable sessions that survive restarts, and on Azure Functions Flex Consumption it can scale out to thousands of instances or in to zero [22][23]. It launched in preview on 13 November 2025 [24]. Its current status was not confirmed (see Loose ends).

#### Orchestration patterns

Agent Framework ships five ready-made multi-agent patterns. The orchestrations page (updated 2026-08-25) [19] describes them:

| Pattern | What it does |
|---|---|
| Sequential | Agents run one after another |
| Concurrent | Agents run in parallel |
| Handoff | An agent passes control to another based on context |
| Group chat | Agents work in a shared conversation |
| Magentic | A manager agent coordinates specialist agents, after Magentic-One [29] |

Human-in-the-loop is built in through tool approval and "request info" steps [19]. A pending request is part of the checkpoint, so a workflow can wait for a person for as long as needed [21].

#### OpenTelemetry

Agent Framework emits traces and metrics using the OpenTelemetry GenAI semantic conventions. The observability page (updated 2026-12-11) [25] gives:

- **Spans:** `invoke_agent <name>`, `chat <model>` and `execute_tool <function>`.
- **Metrics:** `gen_ai.client.operation.duration`, `gen_ai.client.token.usage` and `agent_framework.function.invocation.duration`.
- **Sensitive data:** prompts and responses are left out unless you turn on `ENABLE_SENSITIVE_DATA`.
- **Trace context:** it passes to MCP servers through `params._meta`, except for hosted MCP tools.
- **Backends named:** Azure Monitor, the Aspire Dashboard, Langfuse and MLflow.

#### Identity and governance in code

The framework itself does not hold identities. In Foundry, a hosted agent built with it gets an Entra agent identity [7]. Outside Azure, Entra Agent ID's sidecar SDK and workload identity federation let other agents take part [16].

---

## 4. OpenAI, Anthropic and the strategy

### 4.1 OpenAI

**October 2025 restructuring.** OpenAI's restructuring was announced on 28 October 2025 [52]:

- Microsoft holds roughly 27% of OpenAI on an as-converted, diluted basis, valued at about $135 billion.
- Microsoft keeps IP rights to OpenAI's models and products through 2032.
- Azure API exclusivity lasts until AGI is declared, and an expert panel must verify any such declaration.
- OpenAI committed an incremental $250 billion of Azure purchases, and Microsoft lost its right of first refusal on OpenAI's compute.
- Microsoft may pursue AGI on its own.

**February 2026.** A joint statement on 27 February 2026 said Azure stays the exclusive cloud for OpenAI's stateless APIs, including those that come out of OpenAI's collaboration with Amazon [53].

**April 2026.** The agreement was amended on 27 April 2026 [54][55]:

- Microsoft is OpenAI's "primary cloud partner", and OpenAI products ship first on Azure unless Microsoft "cannot and chooses not to support" them.
- OpenAI may now serve all its products on any cloud.
- Microsoft's licence to OpenAI IP through 2032 became non-exclusive.
- Microsoft no longer pays OpenAI a revenue share, while OpenAI's payments to Microsoft continue through 2030, subject to a cap.

### 4.2 Anthropic

On 18 November 2025 Microsoft, NVIDIA and Anthropic announced a three-way deal [56][57]:

- Anthropic committed to buy $30 billion of Azure compute, with up to one gigawatt of capacity.
- Microsoft committed to invest up to $5 billion in Anthropic, and NVIDIA up to $10 billion.
- Claude stays available across the Copilot family.

**Claude in Microsoft products.**

- Claude reached Researcher and Copilot Studio in September 2025 [46].
- Cowork, built with Anthropic, was announced in March 2026 [11] and reached GA in June 2026 [48].
- Claude in Foundry reached GA, hosted on Azure, in June 2026 [58][59].
- Claude Code is named as a local agent that Entra Agent ID will cover [8], and Claude is a harness in VS Code [44] and an agent on Agent HQ [38].

### 4.3 What Microsoft says its strategy is

Microsoft's own framing at Ignite 2026 was a "frontier ecosystem" [10]:

- Copilot is the user surface across work: Chat, Cowork, Code and Autopilot.
- Agent 365 and Entra govern every agent, whoever made it.
- Foundry builds and runs agents on any model.
- Microsoft IQ supplies the organisation's data as context.

On its own models, Nadella said the MAI models "put additional points on the frontier curve" [10].

### 4.4 Interpretation

This subsection is this document's reading of the evidence above. It is not a Microsoft statement.

- **From one model partner to many.** In 2023–2024 Microsoft's agent story was close to "OpenAI on Azure". By late 2026 the April amendment had made the IP licence non-exclusive and let OpenAI use any cloud [54][55]. Meanwhile Anthropic models run in Foundry, Copilot, Cowork, VS Code and GitHub [38][44][48][58], and Microsoft ships its own MAI models [5][8]. The bet appears to have moved from owning the best model to owning the layer where models are chosen, governed and billed.
- **Identity as the control point.** Agent 365 and Entra Agent ID cover agents built on AWS Bedrock, n8n, Claude Code and GitHub Copilot CLI [8][16]. This is the same play Microsoft made with Active Directory for people and devices. If every agent in a company has to hold a directory identity, the directory owner sits in the middle of every agent's access to data.
- **Open source at the SDK layer, proprietary below it.** Agent Framework, the MCP servers, NLWeb and the VS Code agent code are MIT [27]. The runtime, identity, governance and the data layers (Work IQ, Foundry IQ) are paid services. That is a familiar pattern: the free SDK lowers the cost of starting, and the managed services are where the revenue is.
- **GitHub as the coding-agent marketplace.** Agent HQ lets competitors' agents run inside GitHub [37][38]. GitHub keeps the pull request, the review and the billing whichever model wrote the code.
- **Missing evidence.** Earnings-call statements, which would show how much of this has turned into revenue, were not read for this document (see Loose ends).

---

## 5. Links to search

### 5.1 Agentic retrieval in Azure AI Search (Foundry IQ)

Azure AI Search is now presented as "Foundry IQ (Azure AI Search)" [60]. Its **agentic retrieval** is a multi-query pipeline for RAG and agent workflows. The overview page (updated 2026-11-24) [60] describes four steps:

1. **Call.** The application calls a **knowledge base** with a query and the conversation history.
2. **Plan.** At `low` or `medium` reasoning effort, an LLM plans subqueries and picks knowledge sources. At `minimal`, there is no model planning, and all candidate sources are searched.
3. **Execute.** The subqueries run in parallel. Each can be keyword, vector or hybrid search, and each result set is semantically reranked (the "L2" reranker).
4. **Merge.** Results are combined into extractive grounding data or a synthesised answer with citations, plus an optional activity log of what was queried.

A **knowledge source** is either indexed, meaning a search index on the service, or remote, meaning fetched at query time from another platform [60].

**API versions** [60]:

- `2026-10-01` is the GA contract: minimal, low and medium effort, planning, answer synthesis, citations and server-sent events.
- `2026-11-01-preview` adds the Microsoft Retriever 1 planning model and other preview features.

**Billing** is per token, not per query [60]. The page's worked example shows why the cost can grow quickly: three subqueries, each reranking 50 chunks of 500 tokens, is 75,000 reranking tokens for one user question [60].

Knowledge bases can also be queried through an MCP endpoint, so any MCP-capable agent can use one as a tool [60].

### 5.2 Web grounding: Bing and Web IQ

Foundry offers two kinds of web grounding [61]:

- **Grounding with Bing Search.** For prompt agents in supported regions, it is now powered by Web IQ, and it still needs a Bing project connection.
- **Grounding with Bing Custom Search (preview).** This limits results to chosen domains.

There is also a separate web search tool, recommended for general web search and also powered by Web IQ [61]. The docs are explicit about data handling. With Grounding with Bing Search, customer data "flows outside the Azure compliance boundary" and is governed by the Web IQ terms. The Microsoft Data Protection Addendum does not apply to Bing Custom Search [61]. Apps must also display the returned website and Bing query URLs [61].

### 5.3 Why this matters to a Lucene or OpenSearch specialist

These are this document's observations, not Microsoft's claims.

- **The building blocks are familiar.** Agentic retrieval is query rewriting and query decomposition, run as parallel keyword, vector and hybrid searches, then fused and reranked [60]. Every one of those steps has an open counterpart: BM25 and HNSW vectors in Lucene, hybrid search and reciprocal rank fusion in OpenSearch, and cross-encoder reranking. A small Java version of "plan, fan out, rerank, merge" over Lucene would be a natural Build topic in this repo.
- **Cost moves from per-query to per-token.** A retrieval that fans out into several subqueries, each reranking many chunks, costs many times a single query [60]. Fan-out, rerank depth and chunk size become capacity-planning variables, the same way shard count and replica count are today.
- **MCP is becoming the retrieval interface.** Knowledge bases expose an MCP endpoint [60], toolboxes are MCP endpoints [7], and the Windows registry is an MCP registry [31]. A search engine that agents use will increasingly be reached through MCP as well as REST.
- **Microsoft's internals are not public.** Microsoft does not publish the engine inside Azure AI Search. Nothing in this document says whether it shares code with Lucene, and that should not be assumed (see Loose ends).
- **The open alternative.** The comparable open-source pieces on the OpenSearch side are covered, from the AWS angle, in [document 6](06-aws-agentic-ai.md).

---

## References

Microsoft Foundry and Foundry Agent Service

1. Asha Sharma, "Microsoft Foundry: scale innovation on a modular, interoperable and secure agent stack", Azure blog, 18 Nov 2025. <https://azure.microsoft.com/en-us/blog/microsoft-foundry-scale-innovation-on-a-modular-interoperable-and-secure-agent-stack/>
2. "Accelerating enterprise AI with Microsoft Foundry", Microsoft Tech Community, Nov 2025. <https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/accelerating-enterprise-ai-with-microsoft-foundry/4471122>
3. "What's new in Microsoft Foundry, Oct–Nov 2025", Foundry dev blog. <https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-oct-nov-2025/>
4. "Foundry Agent Service is generally available", Foundry dev blog, 16 Mar 2026. <https://devblogs.microsoft.com/foundry/?p=2053>
5. "What's new in Microsoft Foundry: Build 2026", Foundry dev blog, 2 Jun 2026. <https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-build-2026/>
6. "What's new in Microsoft Foundry, July–August 2026", Foundry dev blog, 9 Sep 2026. <https://devblogs.microsoft.com/foundry/whats-new-in-microsoft-foundry-july-august-2026/>
7. "What is Foundry Agent Service?", Microsoft Learn, updated 2026-12-16. <https://learn.microsoft.com/en-us/azure/foundry/agents/overview>

Ignite 2026

8. Microsoft Ignite 2026 Book of News. <https://news.microsoft.com/events/ignite/2026/book-of-news/>
9. InfoQ, "Microsoft Ignite 2026 recap" (secondary). <https://infoq.com/news/2026/11/microsoft-ignite-2026-recap>
10. Satya Nadella, "Ignite 2026: building the frontier ecosystem", Official Microsoft Blog, 17 Nov 2026. <https://blogs.microsoft.com/blog/2026/11/17/ignite-2026-building-the-frontier-ecosystem/>

Agent 365 and Entra Agent ID

11. Jared Spataro, "Powering frontier transformation with Copilot and agents", Microsoft 365 blog, 9 Mar 2026. <https://microsoft.com/en-us/microsoft-365/blog/2026/03/09/powering-frontier-transformation-with-copilot-and-agents>
12. "Microsoft 365 E7 and Agent 365 are now generally available", Microsoft Tech Community. <https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295>
13. "What's new in Microsoft Agent 365: Ignite 2026", Microsoft Tech Community, 17 Nov 2026, updated 2 Dec 2026. <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>
14. "What's new in Microsoft Entra Agent ID", Microsoft Learn, updated 2026-12-09. <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>
15. "Announcing Microsoft Entra Agent ID", Microsoft Tech Community, May 2025. <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/announcing-microsoft-entra-agent-id-secure-and-manage-ai-agents/3827392>
16. "What is Microsoft Entra Agent ID?", Microsoft Learn, updated 2026-12-08. <https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id>

Agent Framework

17. "Microsoft Agent Framework version 1.0", Agent Framework dev blog, 3 Apr 2026. <https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/>
18. "Microsoft Agent Framework overview", Microsoft Learn, updated 2026-10-28. <https://learn.microsoft.com/en-us/agent-framework/overview/>
19. "Orchestrations", Microsoft Learn, updated 2026-08-25. <https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/>
20. "Workflows concepts", Microsoft Learn, updated 2026-10-28. <https://learn.microsoft.com/en-us/agent-framework/concepts/workflows/>
21. "Checkpoints", Microsoft Learn, updated 2026-12-15. <https://learn.microsoft.com/en-us/agent-framework/workflows/checkpoints>
22. "Durable Task extension", Microsoft Learn. <https://learn.microsoft.com/agent-framework/hosting/durable-extension>
23. "Durable agents with Microsoft Agent Framework", Microsoft Learn. <https://learn.microsoft.com/azure/durable-task/sdks/durable-agents-microsoft-agent-framework>
24. "Bulletproof agents with the Durable Task extension for Microsoft Agent Framework", Microsoft Tech Community, 13 Nov 2025. <https://techcommunity.microsoft.com/t5/apps-on-azure-blog/bulletproof-agents-with-the-durable-task-extension-for-microsoft/ba-p/4467122>
25. "Observability", Microsoft Learn, updated 2026-12-11. <https://learn.microsoft.com/en-us/agent-framework/agents/observability>
26. InfoQ, "Agent Framework harness reaches GA", Aug 2026 (secondary). <https://infoq.com/news/2026/08/agent-framework-harness-ga>

Repositories (read with `gh api` on 2026-12-18)

27. a. <https://github.com/microsoft/agent-framework> (MIT) · b. <https://github.com/microsoft/agent-framework-go> (MIT) · c. <https://github.com/microsoft/semantic-kernel> (MIT) · d. <https://github.com/microsoft/autogen> (archived) · e. <https://github.com/microsoft/magentic-ui> (MIT) · f. <https://github.com/microsoft/NLWeb> (MIT) · g. <https://github.com/Azure/azure-mcp> (archived, MIT) · h. <https://github.com/microsoft/mcp> (MIT) · i. <https://github.com/microsoft/vscode-copilot-chat> (archived; code moved to <https://github.com/microsoft/vscode>, MIT)

Other Microsoft products

28. "Introducing NLWeb: bringing conversational interfaces directly to the web", Microsoft Source. <https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/>
29. "Magentic-One: a generalist multi-agent system for solving complex tasks", Microsoft Research, 4 Nov 2024. <https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/>
30. "Ignite 2025: furthering Windows as the premier platform for developers, governed by security", Windows Developer blog, 18 Nov 2025. <https://blogs.windows.com/windowsdeveloper/2025/11/18/ignite-2025-furthering-windows-as-the-premier-platform-for-developers-governed-by-security>
31. "Model Context Protocol (MCP) on Windows overview", Microsoft Learn, updated 2026-06-04. <https://learn.microsoft.com/en-us/windows/ai/mcp/overview>
32. "Microsoft Foundry on Windows", Windows developer site. <https://developer.microsoft.com/windows/ai/>
33. "Windows ML is generally available", Windows Developer blog, 23 Sep 2025. <https://blogs.windows.com/windowsdeveloper/2025/09/23/windows-ml-is-generally-available>
34. "Foundry Local is generally available", Foundry dev blog, 9 Apr 2026. <https://devblogs.microsoft.com/foundry/foundry-local-ga/>

GitHub and VS Code

35. "Copilot coding agent is now generally available", GitHub changelog, 25 Sep 2025. <https://github.blog/changelog/2025-09-25-copilot-coding-agent-is-now-generally-available/>
36. "About Copilot cloud agent", GitHub Docs. <https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent>
37. "Welcome home, agents", GitHub blog, 28 Oct 2025. <https://github.blog/news-insights/company-news/welcome-home-agents/>
38. "Pick your agent: use Claude and Codex on Agent HQ", GitHub blog, 4 Feb 2026. <https://github.blog/news-insights/company-news/pick-your-agent-use-claude-and-codex-on-agent-hq/>
39. "Claude and Codex now available for Copilot Business and Pro users", GitHub changelog, 26 Feb 2026. <https://github.blog/changelog/2026-02-26-claude-and-codex-now-available-for-copilot-business-pro-users/>
40. "GitHub Copilot CLI is now generally available", GitHub changelog, 25 Feb 2026. <https://github.blog/changelog/2026-02-25-github-copilot-cli-is-now-generally-available/>
41. "GitHub Copilot app generally available", GitHub changelog, 17 Jun 2026. <https://github.blog/changelog/2026-06-17-github-copilot-app-generally-available>
42. "Work from anywhere with a new connected Copilot cloud experience", GitHub changelog, 28 Oct 2026. <https://github.blog/changelog/2026-10-28-work-from-anywhere-with-a-new-connected-copilot-cloud-experience/>
43. Jay Parikh, "GitHub Universe 2026: evolving every layer of the stack", GitHub blog, Oct 2026. <https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/>
44. "Agents overview", Visual Studio Code docs, 15 Dec 2026. <https://code.visualstudio.com/docs/copilot/agents/overview>

Microsoft 365 Copilot and Copilot Studio

45. "Researcher and Analyst are now generally available in Microsoft 365 Copilot", Windows blog (Japan), 5 Jun 2025. <https://blogs.windows.com/japan/2025/06/05/researcher-and-analyst-are-now-generally-available-in-microsoft-365-copilot/>
46. "Expanding model choice in Microsoft 365 Copilot", Microsoft 365 blog, 24 Sep 2025. <https://microsoft.com/en-us/microsoft-365/blog/2025/09/24/expanding-model-choice-in-microsoft-365-copilot/>
47. "Use Claude with Researcher in Microsoft 365 Copilot", Microsoft Support. <https://support.microsoft.com/en-us/microsoft-365-copilot/use-claude-with-researcher-in-microsoft-365-copilot>
48. "Copilot Cowork is now generally available", Microsoft 365 blog, 16 Jun 2026. <https://microsoft.com/en-us/microsoft-365/blog/2026/06/16/copilot-cowork-is-now-generally-available>
49. "New and improved: multi-agent orchestration, connected experiences and faster prompt iteration", Copilot Studio blog. <https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/new-and-improved-multi-agent-orchestration-connected-experiences-and-faster-prompt-iteration/>
50. "New and improved: computer-using agents, a new workflows experience and real-time voice experiences", Copilot Studio blog. <https://www.microsoft.com/en-us/microsoft-copilot/blog/copilot-studio/new-and-improved-computer-using-agents-a-new-workflows-experience-and-real-time-voice-experiences/>
51. "New and improved: GitHub Copilot harness, agent skills and richer context", Copilot Studio blog, 2 Sep 2026. <https://www.microsoft.com/microsoft-copilot/blog/copilot-studio/new-and-improved-github-copilot-harness-agent-skills-and-richer-context/>

OpenAI and Anthropic

52. "The next chapter of the Microsoft–OpenAI partnership", Official Microsoft Blog, 28 Oct 2025. <https://blogs.microsoft.com/blog/2025/10/28/the-next-chapter-of-the-microsoft-openai-partnership/>
53. "Microsoft and OpenAI joint statement on continuing partnership", Official Microsoft Blog, 27 Feb 2026. <https://blogs.microsoft.com/blog/2026/02/27/microsoft-and-openai-joint-statement-on-continuing-partnership/>
54. "The next phase of the Microsoft partnership", OpenAI, 27 Apr 2026. <https://openai.com/index/next-phase-of-microsoft-partnership>
55. "The next phase of the Microsoft–OpenAI partnership", Official Microsoft Blog, 27 Apr 2026. <https://blogs.microsoft.com/blog/2026/04/27/the-next-phase-of-the-microsoft-openai-partnership/>
56. "Microsoft, NVIDIA and Anthropic announce strategic partnerships", Official Microsoft Blog, 18 Nov 2025. <https://blogs.microsoft.com/blog/2025/11/18/microsoft-nvidia-and-anthropic-announce-strategic-partnerships/>
57. "Microsoft, NVIDIA and Anthropic announce strategic partnerships", Anthropic, 18 Nov 2025. <https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships>
58. "Claude in Microsoft Foundry is now generally available", Azure blog, June 2026. <https://azure.microsoft.com/en-us/blog/claude-in-microsoft-foundry-is-now-generally-available/>
59. "Claude models in Microsoft Foundry", Microsoft Learn. <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models>

Search

60. "Agentic retrieval overview: Foundry IQ (Azure AI Search)", Microsoft Learn, updated 2026-11-24. <https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview>
61. "Use Grounding with Bing Search tools with the agents API", Microsoft Learn, updated 2026-12-17. <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/bing-tools>
62. "What is the Azure MCP Server?", Microsoft Learn, updated 2026-12-08. <https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/overview>

---

## Loose ends

Do not quote any of these in an article until they have been checked again.

**Dates and statuses not pinned down**

- **Entra Agent ID GA date.** The "what's new" page treats it as GA [14], but no announcement with a date was found.
- **Agent optimizer.** The Ignite 2026 Book of News says GA [8]. The Learn overview (updated 2026-12-16) [7] and InfoQ [9] say preview. The sources conflict.
- **Hosted agents GA date.** Build said "by early July 2026" [5], and the September recap lists them as GA [6]. The exact day was not found.
- **Durable Task extension.** It launched in preview in November 2025 [24]. Whether it is GA now was not confirmed.
- **Agent HQ.** Whether Claude and Codex on Agent HQ, and mission control itself, have left preview was not confirmed.
- **MCP on Windows and the agent workspace.** Both are still marked prerelease on the Learn page [31]. Nothing found says they are GA.
- **Azure MCP Server.** Its 4.0.0 line is tagged beta [27h]. No GA announcement was found, so whether a GA version exists was not settled.
- **Copilot Studio.** The multi-agent orchestration GA (March 2026), computer-using agents and A2A GA (May 2026), and automatic Entra Agent ID (July 2026) come from search-result snippets of [49], [50] and the Learn "what's new" page. Those pages were not read in full.
- **Agent Framework harness.** Microsoft's Build post (June 2026) calls it stable [5]; InfoQ reports it reaching GA in August 2026 [26]. Which date marks GA is unclear.
- **Agent Framework 1.0 date.** The Microsoft post is dated 3 April 2026 [17]; InfoQ says 2 April.

**Facts from secondary or partial sources**

- **GPT-6.2 Astra and Sol.** The names and their GA in Foundry come only via InfoQ [9]. The Microsoft post it links was not read.
- **Copilot Cowork model names.** Names such as Opus 4.8 and Sonnet 4.6 appear only in secondary coverage, so they are left out of this document.
- **Microsoft's stake in OpenAI.** The roughly 27% figure dates from October 2025 [52]. Whether the April 2026 amendment changed it was not checked.
- **The "50 million agents" figure.** It is Microsoft's own number from the keynote [10] and was not checked independently.

**Licences and repository activity**

- **AutoGen licence.** The GitHub API reports CC-BY-4.0 for the repository, probably because the docs and the code carry separate licence files. The code licence was not checked file by file.
- **Magentic-One licence.** The research page calls it open source but names no licence [29].
- **NLWeb activity.** It has had no releases and no commits since 11 August 2026 [27f]. Whether it is still actively developed is unclear.
- **Star counts.** GitHub star counts returned by the API looked implausible (418 for `microsoft/agent-framework`) and are not quoted.

**Not fetched at all**

- **Earnings calls.** No earnings-call transcript was read (FY26 or FY27 quarters). The strategy section therefore rests on keynotes and partnership posts only.
- **Researcher and Analyst.** The GA source is the Japanese Windows blog [45]. The original Microsoft 365 blog post was not read.
- **Foundry Agent Service, earlier versions.** The threads, messages and runs model of the pre-GA service was not re-checked. Nor was it checked whether a "conversations" object in the current API maps one to one onto the old threads.
- **Bing Search APIs.** The retirement of the standalone Bing Search APIs, widely reported for August 2025, was not checked against a primary source, so it is not stated in the body.
- **Azure AI Search internals.** Whether Azure AI Search's engine shares any code with Lucene is not documented publicly and was not investigated.

**Likely to go stale soon**

- **Copilot Code.** Its GA was "planned for December" 2026 [8].
- **GitHub's Azure migration.** It is expected "early next year" [43].
- **Release numbers.** The Agent Framework releases [27a][27b] and the Azure MCP beta tag [27h] will change within weeks.
