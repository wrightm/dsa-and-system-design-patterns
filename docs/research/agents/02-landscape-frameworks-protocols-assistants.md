# The agent landscape: frameworks, protocols and assistants

Part 2 of the research set on AI agents. This is a map of who builds what, how each piece is licensed, and what each one treats as its core abstraction. It is a snapshot. This field renames, merges and retires products every few months, so every claim below carries a dated source.

## How this was checked

- **Date:** 18 December 2026.
- **Method:**
  - Web search to find each item.
  - The primary page fetched where one exists: vendor documentation, vendor blog or press release, Linux Foundation press release, or specification site.
  - GitHub repository metadata (licence, archived flag, latest release and date) read with read-only `gh api` calls on the same day.
  - Secondary sources (press, Wikipedia, analyst notes) are used only where no primary source could be found, and are marked "secondary" where they appear.
- **What "licence" means here:** the SPDX licence GitHub reports for the repository on 18 December 2026, unless the vendor's own documentation says otherwise. Where the two disagree, both are given.
- **Version numbers** are the latest GitHub release on 18 December 2026. They will be stale within weeks.
- **Vendor figures** (adoption, install counts, safety rates) are reported as claims, not facts.
- Anything that could not be confirmed from a primary source, or where sources conflict, is listed under "Loose ends" at the bottom and is not stated as fact in the body.

## Contents

1. [Vendor agent SDKs and platforms](#1-vendor-agent-sdks-and-platforms)
2. [Open-source frameworks](#2-open-source-frameworks)
3. [Protocols](#3-protocols)
4. [Commerce and payment protocols](#4-commerce-and-payment-protocols)
5. [General assistants and computer-use agents](#5-general-assistants-and-computer-use-agents)
6. [Deep-research agents](#6-deep-research-agents)
7. [Architectural differences](#7-architectural-differences)
8. [What has declined, merged or been retired](#8-what-has-declined-merged-or-been-retired)
9. [Loose ends](#loose-ends)

---

## 1. Vendor agent SDKs and platforms

Each model vendor now offers at least three layers:

- **A raw model API with tool calling.** You write the loop yourself.
- **An SDK that runs the loop for you.**
- **A hosted runtime that runs the loop and the sandbox on the vendor's infrastructure.**

The table below sorts the offerings into those layers. Details and sources follow.

| Vendor | Raw API with tools | Loop library (you host) | Hosted harness or runtime |
| --- | --- | --- | --- |
| Anthropic | Messages API tool use | Claude Agent SDK | Claude Managed Agents (beta) |
| OpenAI | Responses API | Agents SDK (Python, TypeScript) | Sandboxes and harness in the Agents SDK docs; AgentKit's Agent Builder is being retired |
| Google | Gemini API (Interactions API) | Agent Development Kit (ADK) | Gemini Enterprise Agent Platform, which includes Agent Runtime |
| Microsoft | Azure / Foundry model APIs | Microsoft Agent Framework | Foundry Hosted Agents |
| AWS | Bedrock model APIs | Strands Agents | Bedrock AgentCore |

### Anthropic

**Messages API tool use.**
- Commercial API. You declare tools with a JSON Schema. Claude replies with `stop_reason: "tool_use"` and one or more `tool_use` blocks, your code runs each tool, and you send back a `tool_result` ([tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)).
- The docs separate two kinds of tool:
  - **Client tools** run in your application. They include your own tools and Anthropic-schema tools: bash, text editor, computer use, browser use and memory.
  - **Server tools** run on Anthropic's infrastructure: web search, web fetch, code execution, tool search, advisor, and the MCP connector.
- The SDKs include a beta **tool runner** that runs the round trip for you ([tool runner](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner)).
- Core abstraction: the message list plus tool-use/tool-result blocks. The loop is yours.

**Claude Agent SDK.**
- Python and TypeScript packages, `claude-agent-sdk` and `@anthropic-ai/claude-agent-sdk`. Formerly the Claude Code SDK ([migration guide](https://code.claude.com/docs/en/agent-sdk/migration-guide)).
- The overview describes it as giving you the tools, agent loop and context management that power Claude Code, as a library. It runs the Claude Code binary under the hood. Features: built-in tools, hooks, subagents, MCP, permissions, sessions, skills and plugins ([overview](https://code.claude.com/docs/en/agent-sdk/overview)).
- Licence:
  - The GitHub repository `anthropics/claude-agent-sdk-python` reports MIT.
  - The documentation says use is governed by Anthropic's Commercial Terms of Service.
  - See "Loose ends".
- Latest Python release on 18 December 2026: v0.2.199 (17 December 2026).
- Core abstraction: a pre-built agent loop (`query()` or a client session) with a tool set and permission hooks.

**Claude Managed Agents.**
- Announced 8 April 2026 as a public beta ([announcement](https://claude.com/blog/claude-managed-agents)). Still beta: every endpoint needs the `managed-agents-2026-04-01` beta header ([overview](https://platform.claude.com/docs/en/managed-agents/overview)).
- A hosted, configurable harness. It is built on four concepts:
  - **Agent:** the model, system prompt, tools, MCP servers and skills.
  - **Environment:** where sessions run, either an Anthropic-managed cloud sandbox or a self-hosted sandbox.
  - **Session:** a running agent instance.
  - **Events:** the messages exchanged, streamed over server-sent events.
- Also offered on Amazon Bedrock, Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed), all in beta.
- Not eligible for Zero Data Retention, except self-hosted deployments under Legacy ZDR.
- The announcement gives pricing as tokens plus $0.08 per session-hour. Multi-agent coordination and outcome-based self-evaluation are in research preview.
- Commercial.

### OpenAI

**Responses API.**
- The current API for tool-using model calls. The **Assistants API was sunset on 26 August 2026**, and its migration guide points to the Responses API ([migration guide](https://developers.openai.com/api/docs/assistants/migration)).
- OpenAI also published **Open Responses**, a specification based on the Responses API, first announced on 15 January 2026. It became an Agentic AI Foundation project on 22 October 2026 ([LF press release](https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox)).

**Agents SDK.**
- Open source: `openai/openai-agents-python` (MIT, v0.27.0 on 9 December 2026) and `openai/openai-agents-js` (MIT).
- Core abstractions: Agent (instructions plus tools), handoffs between agents, guardrails, sessions and tracing.
- The 15 April 2026 update added native sandbox execution with named providers: Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop and Vercel. It also added a Manifest abstraction for the workspace, snapshot and rehydrate, and support for MCP, skills, AGENTS.md, shell and apply-patch ([announcement](https://openai.com/index/the-next-evolution-of-the-agents-sdk/)).
- That announcement shipped Python first. The current sandbox guide lists both Python and TypeScript, with TypeScript in beta ([sandboxes guide](https://developers.openai.com/api/docs/guides/agents/sandboxes)). The same guide mentions an OpenAI-managed harness; its status is a loose end.

**AgentKit.**
- Launched 6 October 2025 with three parts: Agent Builder (a visual canvas), a Connector Registry and ChatKit (embeddable chat UI) ([announcement](https://openai.com/index/introducing-agentkit/)).
- An update note on that page, dated 3 June 2026, says **Agent Builder and Evals are winding down and are unavailable from 30 November 2026**. Developers writing code are pointed to the Agents SDK, and everyone else to Workspace Agents in ChatGPT.
- Read critically: OpenAI's visual builder lasted just over a year.

### Google

**Agent Development Kit (ADK).**
- Open source: `google/adk-python`, Apache-2.0, v2.17.1.
- On 13 October 2026 Google announced ADK in five languages: Python, Go, TypeScript, Java and Kotlin. Every language has an MCP client and A2A support. ADK 2.0 adds a graph workflow runtime ([Google Cloud blog](https://cloud.google.com/blog/topics/developers-practitioners/one-agent-development-kit-five-languages)).
- Core abstractions:
  - Agents that call tools in a model-driven loop.
  - Since 2.0, graph workflows.

**Gemini Enterprise Agent Platform.**
- Announced 22 April 2026 as the evolution of Vertex AI. Google says all Vertex AI services are now delivered through it ([announcement](https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform)).
- It contains:
  - **Agent Runtime**, for deploying long-running agents.
  - **Agent Studio**, a low-code builder.
  - **ADK.**
- The product formerly called Vertex AI Agent Engine is now Agent Runtime. This document's agent could not confirm it, but the Google document confirms it from Google's own docs, where the old name survives in the ADK memory URI `agentengine://` ([07, section 1.1](07-google-agentic-ai.md#11-current-names-and-old-names)). The exact date of the rename (22 April or 14 May 2026) is still open.
- Commercial.

### Microsoft

**Microsoft Agent Framework (MAF).**
- Introduced in October 2025 as the open-source successor that unifies Semantic Kernel and AutoGen ([introduction](https://devblogs.microsoft.com/foundry/introducing-microsoft-agent-framework-the-open-source-engine-for-agentic-ai-apps/)).
- Version 1.0 for .NET and Python was announced in April 2026 ([1.0 post](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)). The repository is MIT; the latest release was python-1.28.0 on 15 December 2026.
- Core abstractions:
  - Agents.
  - Graph-based Workflows with checkpointing.
  - Built-in orchestrations: sequential, concurrent, handoff, group chat and Magentic-One.
- Protocol support: MCP and A2A, with AG-UI in preview.
- InfoQ (secondary) reports that the Agent Harness and Foundry Hosted Agents reached general availability after Build 2026 ([InfoQ](https://infoq.com/news/2026/08/agent-framework-harness-ga)).

**What happened to AutoGen and Semantic Kernel.**
- The `microsoft/autogen` repository is **archived**. Its README says the project is "archived and no longer maintained", with no bug or security fixes, and points to MAF.
- The `microsoft/semantic-kernel` README says "Semantic Kernel is now Microsoft Agent Framework" and calls MAF its "enterprise-ready successor". The repository (MIT; C#, Python and Java) is not archived.

### AWS

**Strands Agents.**
- Open source, Apache-2.0. The Python repository `strands-agents/sdk-python` now redirects to `strands-agents/harness-sdk`.
- SDKs for Python and TypeScript; Rust is in developer preview.
- Core abstraction: a model-driven loop. You give a model a prompt and tools and let it plan, and the loop runs in your process.

**Amazon Bedrock AgentCore.**
- Generally available since October 2025 ([AWS blog](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-agentcore-is-now-generally-available)). A set of managed services for running agents built with any framework.
- The **AgentCore harness**, a managed agent loop, reached general availability on 17 June 2026. It can export to Strands code, and AWS said a Claude Agent SDK export was coming "soon" ([What's New](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-bedrock-agentcore-harness-generally-available)).
- Commercial.

**The pattern across vendors.** By late 2026 all five vendors sell a managed harness: Anthropic Managed Agents, the OpenAI sandbox harness, Google Agent Runtime, Microsoft Foundry Hosted Agents and AWS AgentCore harness. The trend is clear: the agent loop is becoming something you rent alongside the sandbox, rather than code you write.

---

## 2. Open-source frameworks

Licences, versions and archive status are from GitHub on 18 December 2026.

| Framework | Maker | Licence | Language | Core abstraction | Latest seen | Status |
| --- | --- | --- | --- | --- | --- | --- |
| [LangChain](https://github.com/langchain-ai/langchain) | LangChain Inc. | MIT | Python, JS | `create_agent` with middleware | langchain-core 1.9.5 | Active |
| [LangGraph](https://github.com/langchain-ai/langgraph) | LangChain Inc. | MIT | Python, JS | Explicit state graph (nodes, edges, checkpointed state) | 1.3.4 | Active |
| [LlamaIndex](https://github.com/run-llama/llama_index) | LlamaIndex Inc. | MIT | Python, TS | Event-driven Workflows (`@step`) | 0.14.26 | Active, but the company's focus has moved to LlamaParse |
| [CrewAI](https://github.com/crewAIInc/crewAI) | CrewAI Inc. | MIT | Python | Crews (role-based agents and tasks) and Flows (event-driven) | 1.15.52 (11 Dec 2026) | Active |
| [AG2](https://github.com/ag2ai/ag2) | Community fork of AutoGen | Apache-2.0 | Python | From v1.0, a protocol-driven framework; classic ConversableAgent/GroupChat moved to `ag2-classic` | 1.4.3 (17 Dec 2026) | Active |
| [AutoGen](https://github.com/microsoft/autogen) | Microsoft | GitHub reports CC-BY-4.0 | Python, .NET | Conversable agents, group chat | n/a | **Archived**, superseded by MAF |
| [Semantic Kernel](https://github.com/microsoft/semantic-kernel) | Microsoft | MIT | C#, Python, Java | Kernel plus plugins | n/a | Superseded by MAF |
| [smolagents](https://github.com/huggingface/smolagents) | Hugging Face | Apache-2.0 | Python | CodeAgent (writes Python as its action) or ToolCallingAgent | 1.26.1 | Active |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | Pydantic | MIT | Python | Typed agent loop with structured output; also a "Pydantic AI Harness" | 2.82.0 | Active |
| [DSPy](https://github.com/stanfordnlp/dspy) | Stanford NLP | MIT | Python | Declarative modules and signatures compiled by optimisers ("programming, not prompting") | 3.5.0 | Active |
| [Mastra](https://github.com/mastra-ai/mastra) | Mastra | Apache-2.0, except `ee/` directories (enterprise licence) | TypeScript | Agents plus graph workflows (`.then`, `.branch`, `.parallel`) | @mastra/core 1.91.0 | Active |
| [Letta](https://github.com/letta-ai/letta) | Letta (formerly MemGPT) | Apache-2.0 | Python | Stateful agents with managed memory | 0.16.8 (14 May 2026) | Server repo frozen; work moved to `letta-code` |
| [Haystack](https://github.com/deepset-ai/haystack) | deepset | Apache-2.0 | Python | Pipelines of components, plus agents | 3.6.0 | Active |
| [Agno](https://github.com/agno-agi/agno) | Agno (formerly Phidata) | Apache-2.0 | Python | Agents, teams, workflows; now marketed with an "AgentOS" runtime | 3.3.4 | Active |

Notes on the less obvious rows:

- **LangChain and LangGraph 1.0.**
  - The 1.0 release made `create_agent`, built on LangGraph and extended through middleware, the standard way to build an agent. `create_react_agent` is deprecated ([LangChain blog](https://blog.langchain.com/langchain-langgraph-1dot0)).
  - In practice LangChain is now the high-level agent API and LangGraph is the runtime underneath it.
- **LlamaIndex.**
  - The framework still ships releases.
  - The README now says the company's focus has moved to LlamaParse, its document-parsing product. That is a decline signal for the agent framework rather than a deprecation.
  - Workflows are event-driven: each `@step` consumes one event type and emits another ([Workflows docs](https://developers.llamaindex.ai/python/framework/understanding/workflows/)).
- **AG2 and AutoGen.**
  - AG2 is a fork led by AutoGen's original creators, Chi Wang and Qingyun Wu.
  - Two projects now carry the AutoGen lineage: AG2 (community, active) and Microsoft's AutoGen (archived, folded into MAF).
  - From AG2 v1.0, `ag2` imports a new protocol-driven framework. Code written against the classic API has to move to `ag2ai/ag2-classic`.
- **smolagents.** The documentation argues for code as the action format and cites the CodeAct paper ([arXiv 2402.01030](https://arxiv.org/abs/2402.01030)): the model writes a Python snippet that calls tools, rather than emitting one JSON tool call per step ([conceptual guide](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents)).
- **Letta.** The `letta-ai/letta` README says current development is in `letta-ai/letta-code`, and that the V1 API server has been retired to an archive branch.
- **Agno.** Renamed from Phidata in January 2025 ([Agno blog](https://www.agno.com/blog/introducing-agno)).

---

## 3. Protocols

Four layers have emerged, each with its own protocol:

- **MCP:** agent to tools.
- **A2A:** agent to agent.
- **AG-UI:** agent to user interface.
- **Agent Client Protocol:** editor to coding agent.

On top of these sit two packaging conventions, **AGENTS.md** and **Agent Skills**, and a group of commerce protocols (section 4).

```mermaid
flowchart LR
    U[User interface] <-- AG-UI --> A[Agent]
    E[Code editor] <-- Agent Client Protocol --> A
    A <-- MCP --> T[Tools, data, prompts]
    A <-- A2A --> B[Other agent]
    A -. reads .-> M[AGENTS.md and Agent Skills]
    A <-- ACP / AP2 / UCP --> C[Merchant or payment provider]
```

### The Agentic AI Foundation (AAIF)

Several of these protocols now sit under one roof, so the foundation comes first.

- **Founding.** The Linux Foundation formed the AAIF on 9 December 2025 ([LF press release](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)).
  - Three founding projects: MCP (from Anthropic), goose (from Block) and AGENTS.md (from OpenAI).
  - Platinum members: AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft and OpenAI.
- **A2A joined on 17 August 2026** ([AAIF blog](https://aaif.io/blog/a2a-joins-aaif)).
- **Four projects joined on 22 October 2026:**
  - Agent Skills (Anthropic).
  - Open Responses (OpenAI).
  - OpenEnv (Hugging Face).
  - OpenSandbox (Alibaba).
  - Source: [LF press release](https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox).
- **Project list and stages** on the foundation's GitHub profile, 18 December 2026 ([github.com/aaif](https://github.com/aaif)):
  - **Impact:** Agent Skills, AGENTS.md, goose, MCP, Open Responses.
  - **Growth:** Agent Router, A2A, agentgateway, OpenEnv.
  - **Sandbox:** OpenSandbox.
- A Cloud Security Alliance research note (secondary) says Agent Router, formerly Envoy AI Gateway, joined on 10 September 2026 ([CSA note](https://labs.cloudsecurityalliance.org/research/csa-research-note-aaif-agent-stack-standards-governance-2026/)).

The critical reading: the large vendors have put their competing protocols under one neutral foundation. MCP, A2A, AGENTS.md, Agent Skills and Open Responses all sit in AAIF. That lowers the risk of a format war. It also concentrates governance in a foundation whose platinum members are those same vendors.

### MCP (Model Context Protocol)

- **What it is.** A protocol for connecting a model application (the host and its client) to servers that expose tools, resources and prompts. It uses JSON-RPC 2.0 messages encoded in UTF-8.
- **Current spec: 2026-07-28.** Announced by the lead maintainers ([MCP blog](https://blog.modelcontextprotocol.io/posts/2026-07-28/)). The previous stable revision was 2025-11-25. The main changes:
  - **Stateless core.** The initialize/initialized handshake and the `Mcp-Session-Id` header are retired.
  - **Multi Round-Trip Requests** replace server-initiated requests (elicitation, sampling, roots). Servers no longer start requests of their own.
  - **New HTTP headers.** Streamable HTTP requests carry `Mcp-Method` and `Mcp-Name` headers, so gateways can route without parsing the body.
  - **Cacheable lists.** List results can be cached, using `ttlMs` and `cacheScope`.
  - **Authorisation.** RFC 9207 issuer validation, and a move from Dynamic Client Registration to Client ID Metadata Documents.
  - **Deprecations.** Roots, Sampling and Logging are deprecated, with at least 12 months of support. The legacy HTTP+SSE transport is deprecated with a one-year offramp.
  - **Extensions.** Tasks move into an extension (`io.modelcontextprotocol/tasks`) under a new formal extensions framework.
  - **SDKs.** Tier 1 SDKs (TypeScript, Python, Go, C#) support the revision; Rust is in beta.
- **Transports** ([2026-07-28 transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)):
  - **stdio:** newline-delimited JSON-RPC over a subprocess's standard input and output.
  - **Streamable HTTP:** POST to a single endpoint. The reply is either plain JSON or a server-sent-events stream scoped to that request.
  - Custom transports are allowed.
- **Governance** ([governance page](https://modelcontextprotocol.io/community/governance)):
  - **Legal home.** The project is "Model Context Protocol a Series of LF Projects, LLC", inside AAIF.
  - **Licences.** Code and specification are Apache-2.0; documentation is CC-BY-4.0.
  - **Lead Maintainers:** David Soria Parra and Den Delimarsky.
  - **Core Maintainers:** Peter Alexander, Caitie McCaffrey, Kurtis Van Gent, Clare Liguori, Paul Carleton and Nick Cooper.
  - **Membership** is held by individuals, not companies.
  - **Change process.** Changes go through Specification Enhancement Proposals (SEPs).

### A2A (Agent2Agent)

- **What it is.** A protocol for one agent to discover another and delegate work to it, without either seeing the other's internals ([specification](https://a2a-protocol.org/latest/specification/)).
- **Core objects:**
  - **Agent Card:** a discoverable description of an agent's skills, endpoint and authentication.
  - **Message**, made of **Parts.**
  - **Task:** a stateful unit of work.
  - **Artifact:** an output.
  - **Context:** groups related tasks.
  - **Extension.**
- **Task states:** submitted, working, input-required, auth-required, completed, failed, canceled and rejected.
- **Updates** arrive by polling, by streaming over SSE, or by webhook push notification.
- **Bindings:**
  - Three standard bindings: JSON-RPC, gRPC and HTTP+JSON (REST). Custom bindings are allowed.
  - The protobuf file `spec/a2a.proto` is normative.
  - Clients send an `A2A-Version` header. Published versions are 0.1.0, 0.2.6, 0.3.0 and 1.0.0.
- **History:**
  - Google donated A2A to the Linux Foundation in June 2025 ([Google blog](https://developers.googleblog.com/en/google-cloud-donates-a2a-to-linux-foundation/), [LF press release](https://linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents)).
  - Version 1.0, the first stable specification, shipped in March 2026 according to the [AAIF blog](https://aaif.io/blog/a2a-joins-aaif). The GitHub release v1.0.1 is dated 28 May 2026.
  - A2A moved into AAIF on 17 August 2026.
- **Repository:** `a2aproject/A2A`, Apache-2.0.
- **Adoption (claimed):** the Linux Foundation reported more than 150 supporting organisations on 9 April 2026, and integrations in Azure AI Foundry, Copilot Studio and Bedrock AgentCore Runtime ([LF press release](https://linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)).

**MCP versus A2A.**
- MCP treats the other side as a tool: a function you call and get a result from.
- A2A treats the other side as an opaque peer that may take time, ask for input, and return artifacts as a long-running task.
- The line blurs in practice. MCP has a tasks extension, and an A2A agent can be wrapped as an MCP tool.

### Two different "ACP"s

Two agent protocols share the abbreviation ACP: IBM's Agent Communication Protocol and Zed's Agent Client Protocol.

| | Agent Communication Protocol | Agent Client Protocol |
| --- | --- | --- |
| Origin | IBM Research, BeeAI project | Zed Industries, now co-governed with JetBrains |
| Purpose | Agent-to-agent messaging over REST | Connects a code editor to a coding agent, the way LSP connects an editor to a language server |
| Status | **Merged into A2A** in August 2025. The repository `i-am-bee/acp` is archived (Apache-2.0); its README says "ACP is now part of A2A under the Linux Foundation!" ([LF AI & Data](https://lfaidata.foundation/?p=7689)) | Active. Latest schema release v1.39.0 on 16 December 2026. Repository `agentclientprotocol/agent-client-protocol`, Apache-2.0 |
| Transport | HTTP | JSON-RPC over stdio for local agents. HTTP or WebSocket for remote agents is still being worked on ([introduction](https://agentclientprotocol.com/overview/introduction)) |
| Governance | Linux Foundation, through A2A | Interim joint governance by Zed and JetBrains. Lead Maintainers Ben Brandt (Zed) and Sergey Ignatov (JetBrains). Stated aim: move to an independent foundation ([governance](https://agentclientprotocol.com/community/governance)) |

The Agent Client Protocol reuses MCP's JSON types where they overlap. JetBrains launched an ACP Agent Registry in beta on 28 January 2026 ([JetBrains blog](https://blog.jetbrains.com/ai/2026/01/acp-agent-registry/)).

A third "ACP", the Agentic Commerce Protocol, is covered in section 4.

### AGENTS.md

- **What it is.** A plain Markdown file at the root of a repository, described as "a README for agents". It holds build commands, test commands and conventions for coding agents ([agents.md](https://agents.md/)).
  - There is no schema.
  - Nested files in subdirectories are supported; the closest one takes precedence.
- **Origin.** Released by OpenAI in August 2025.
- **Governance and licence.** A founding AAIF project. The repository `agentsmd/agents.md` is MIT.
- **Adoption.** The site lists many tools that read it, including Codex, Jules, Gemini CLI, Cursor and the GitHub Copilot coding agent. It claims use in more than 60,000 open-source projects (a claim, not checked).

### Agent Skills

- **What it is.** A skill is a folder containing a `SKILL.md` file (YAML front matter plus instructions) and optional scripts and resources. The agent loads the name and description up front and reads the rest only when it needs it.
- **History:**
  - Anthropic published it as an open standard at agentskills.io on 18 December 2025 (reported by [Simon Willison](https://simonwillison.net/2025/Dec/19/agent-skills), secondary).
  - Donated to AAIF on 22 October 2026 ([Anthropic announcement](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)).
- **Maintainers and licence.** Lead Maintainers are David Soria Parra and Mahesh Murag. The repository `agentskills/agentskills` is Apache-2.0.
- **Adoption (vendor claims).** Anthropic claims more than 70 supporting platforms, including ChatGPT, Cursor, GitHub Copilot and VS Code, about one million published skills and about 280 million installs.

### AG-UI (Agent-User Interaction Protocol)

- **What it is.** An event-based protocol for streaming an agent's progress, state changes, tool calls and UI requests to a front end, over HTTP or WebSockets ([introduction](https://docs.ag-ui.com/introduction)).
  - It came out of CopilotKit's work with LangChain and CrewAI.
  - It positions itself as the third leg beside MCP (agent to tools) and A2A (agent to agent).
  - It is not the same as Google's A2UI, a separate format for agents to describe UI.
- **Licence.** The repository `ag-ui-protocol/ag-ui` is MIT.
- **Governance.** No foundation governance is stated.
- **Adoption.** Microsoft Agent Framework lists AG-UI support in preview. AWS has published a guide to using AG-UI with AgentCore ([AWS blog](https://aws.amazon.com/blogs/machine-learning/build-generative-ui-for-ai-agents-on-amazon-bedrock-agentcore-with-the-ag-ui-protocol/)). Wider adoption lists come from AG-UI's own materials and are treated as claims.

---

## 4. Commerce and payment protocols

Three protocols attempt to let an agent buy something on a user's behalf. They overlap in places, and their sponsors compete.

| Protocol | Sponsors | What it covers | Licence | Governance | Source |
| --- | --- | --- | --- | --- | --- |
| **Agentic Commerce Protocol (ACP)** | Stripe and OpenAI, with Meta listed as a co-creator on the spec site | Checkout, cart and product feed, delegated payment (a scoped payment token passed to the merchant), delegated authentication, orders, webhooks | Apache-2.0 | Sponsor-led; no foundation found | [Stripe docs](https://docs.stripe.com/agentic-commerce/protocols/acp), [agenticcommerce.dev](https://agenticcommerce.dev) |
| **AP2 (Agent Payments Protocol)** | Google | Payments by agents; the detailed design was not read for this note | Apache-2.0 | Unclear; see "Loose ends" | Repository `google-agentic-commerce/AP2` |
| **UCP (Universal Commerce Protocol)** | Google | Merchant capability discovery through a `/.well-known/ucp` manifest; checkout over REST, MCP or A2A. Google describes AP2 as complementary | Not checked | Unclear; see "Loose ends" | [Google developers blog](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/), [Merchant docs](https://developers.google.com/merchant/ucp) |

- **Agentic Commerce Protocol.** It launched with Instant Checkout in ChatGPT ([Stripe newsroom](https://stripe.com/newsroom/news/stripe-openai-instant-checkout)). The spec repository is versioned by date: 2025-09-29, 2025-12-12, 2026-01-16, 2026-01-30 and 2026-04-17.
- **UCP** was announced on 11 January 2026.
- **AP2** is cited by the Linux Foundation as having more than 60 supporting organisations, as of April 2026. Its repository's last push was 17 June 2026.

The critical reading:
- These protocols are where agent standards meet existing business interests: payment networks, marketplaces and ad platforms.
- None of them sits in AAIF as of 18 December 2026, according to the AAIF project list.
- Two of the three come from Google.

---

## 5. General assistants and computer-use agents

"Computer use" means an agent that sees a screen, usually as screenshots, and acts with mouse and keyboard. Browser agents do the same inside a browser, often reading the page structure as well as pixels. Most consumer products here have been renamed, merged or retired at least once since 2025.

### OpenAI: Operator, ChatGPT agent, Atlas, and ChatGPT Work

The sequence, as far as the sources allow:

1. **Operator**: a browser agent. It was folded into **ChatGPT agent**, launched 17 July 2025. Secondary sources give Operator's end as 31 August 2025.
2. **Atlas**, an agentic web browser from OpenAI, launched in October 2025 and has since been retired ([help article](https://help.openai.com/en/articles/20001371)). Secondary sources give the switch-off date as 9 August 2026.
3. On 9 July 2026 OpenAI announced **ChatGPT Work** ([announcement](https://openai.com/index/chatgpt-for-your-most-ambitious-work/)):
   - A desktop app with a built-in browser and computer use.
   - Codex is merging into that desktop app.
   - The Atlas browser is being sunset.
   - An update on the same page, dated 14 December 2026, says Chat and Work have merged.
4. The ChatGPT agent help page now says "ChatGPT agent mode is no longer available" and points to Work and its cloud browser ([help article](https://help.openai.com/en/articles/11752874-chatgpt-agent)). It gives no date.

### Anthropic: computer use and Claude in Chrome

- **Computer use** is an Anthropic-schema client tool in the Messages API. Claude returns screenshot, click and type actions, and your code carries them out in an environment you control. A separate **browser use** tool covers web pages ([tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)).
- **Claude in Chrome:**
  - A Chrome extension that lets Claude navigate and act in the user's own browser.
  - Anthropic announced general availability on all paid plans on 26 August 2026 ([announcement](https://claude.com/resources/articles/claude-in-chrome-generally-available)).
  - It acts without approval for each step. A classifier checks each action instead.
  - It is not available on other Chromium browsers or on mobile.
  - The prompt-injection figures in the announcement are vendor-reported.
  - A Claude Code release-notes entry from late June 2026 also refers to general availability; see "Loose ends".

### Google: Project Mariner, Gemini Agent and Chrome auto browse

- **Project Mariner** was Google DeepMind's browser-agent research prototype. Secondary reporting says Google shut it down on 4 May 2026 and folded the capability into Gemini Agent and Chrome ([Android Headlines](https://www.androidheadlines.com/2026/05/google-shuts-down-project-mariner-ai-agent.html), secondary).
- **Chrome auto browse** is the primary-source product: Gemini acts in Chrome for US AI Pro and Ultra subscribers ([Google blog](https://blog.google/products-and-platforms/products/chrome/gemini-3-auto-browse/)).
- **For developers:**
  - The **Gemini 2.5 Computer Use** model ([announcement](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-computer-use-model/)) is now listed as shut down.
  - Computer use is now a tool on Gemini 3-series models ([computer use docs](https://ai.google.dev/gemini-api/docs/interactions/computer-use)).

### Perplexity Comet

- An AI-first web browser with an assistant that can act on pages.
- Launched to subscribers on 9 July 2025 ([Perplexity blog](https://www.perplexity.ai/hub/blog/introducing-comet)).
- Free worldwide from 2 October 2025 ([Perplexity blog](https://www.perplexity.ai/hub/blog/comet-is-now-available-to-everyone-worldwide)).
- Later released on Android ([Perplexity blog](https://www.perplexity.ai/hub/blog/comet-for-android-is-here)).
- Commercial, closed source. The iOS release date and the state of Amazon's lawsuit over Comet's shopping agent come only from secondary sources (see "Loose ends").

### Manus

- A general-purpose autonomous agent from the Singapore-based company Butterfly Effect.
- **Meta acquired Manus** at the end of December 2025 ([TechCrunch](https://techcrunch.com/2025/12/29/meta-just-bought-manus-an-ai-startup-everyone-has-been-talking-about), [CNBC](https://www.cnbc.com/2025/12/30/meta-acquires-singapore-ai-agent-firm-manus-china-butterfly-effect-monicai.html)). The reported price is "more than $2 billion", from WSJ reporting relayed by others.
- Meta has since built Manus into its business tools, including Ads Manager ([Meta for Business](https://business.meta.com/news/unlocking-the-power-of-manus-in-metas-business-and-creator-tools/)).
- Closed source. There is no official open-source Manus repository.

### Open-source computer and browser agents

- **browser-use** (`browser-use/browser-use`, MIT, 1.0.12):
  - A Python library for driving a real browser over the Chrome DevTools Protocol.
  - In current versions the model writes Python in a REPL to drive the browser, which is a code-as-action design.
  - The company also sells a hosted cloud.
- **Open Interpreter** (`openinterpreter/openinterpreter`, Apache-2.0):
  - Started in 2023 as a "let the model run code on your computer" project.
  - The repository is now written in Rust and describes itself as "a coding agent optimized for low-cost models".
  - That is a pivot from its original pitch.

---

## 6. Deep-research agents

A deep-research agent takes a question, plans searches, reads many sources over minutes, and writes a cited report. All the main versions use some kind of orchestrator: a lead loop that plans and spawns or calls searchers.

| Product | Maker | Access | Architecture notes | Source |
| --- | --- | --- | --- | --- |
| Deep research (API) | OpenAI | Models `o3-deep-research-2025-06-26` and `o4-mini-deep-research-2025-06-26` through the API | Single model trained for long browsing; the cookbook page is now marked archived | [Cookbook](https://developers.openai.com/cookbook/examples/deep_research_api/introduction_to_deep_research_api) |
| Gemini Deep Research agent | Google | Interactions API only, preview. Models `deep-research-preview-04-2026` and `deep-research-max-preview-04-2026` | Asynchronous: requires `background=true` and polling | [AI Studio docs](https://aistudio.google.com/docs/deep-research) |
| Research | Anthropic | In the Claude apps | Orchestrator-worker: a lead agent plans, spawns parallel search subagents, then a citation agent attributes claims (described June 2025) | [Anthropic engineering](https://www.anthropic.com/engineering/built-multi-agent-research-system) |
| GPT Researcher | Open source | `assafelovic/gpt-researcher`, Apache-2.0 | Planner plus parallel researcher agents | GitHub |
| Open Deep Research | LangChain | `langchain-ai/open_deep_research`, MIT | LangGraph-based; **repository archived** | GitHub |
| open_deep_research example | Hugging Face | `examples/open_deep_research` in smolagents | CodeAgent-based reproduction | GitHub |

Anthropic's engineering post is the most detailed public description of a deep-research architecture by a vendor, and is worth reading in full before writing about the pattern.

---

## 7. Architectural differences

Under the branding there are three ways to decide what happens next. Most frameworks now support more than one.

```mermaid
flowchart TB
    subgraph G["1. Explicit graph (developer decides the shape)"]
        direction LR
        g1[Node: classify] --> g2{Edge condition}
        g2 -- refund --> g3[Node: refund agent]
        g2 -- question --> g4[Node: answer agent]
        g3 --> g5[Node: summarise]
        g4 --> g5
    end
    subgraph L["2. LLM-driven loop (model decides the next step)"]
        direction LR
        l1[Model call] --> l2{Tool call in reply?}
        l2 -- yes --> l3[Run tool, append result] --> l1
        l2 -- no --> l4[Final answer]
    end
    subgraph C["3. Code as action (model writes the step)"]
        direction LR
        c1[Model writes Python] --> c2[Sandbox runs it, calling several tools] --> c3[Output and errors back to model] --> c1
    end
```

**1. Explicit graph.**
- The developer defines nodes (steps, possibly each an LLM call) and edges (transitions, possibly conditional).
- State is passed along and can be checkpointed, so a run can pause for a human and resume.
- Examples:
  - LangGraph.
  - Microsoft Agent Framework Workflows.
  - ADK 2.0 graph workflows.
  - Mastra workflows.
  - LlamaIndex Workflows: an event-driven variant where edges are implied by event types.
  - CrewAI Flows.
  - Haystack pipelines.
- Strengths: control flow you can predict, test and audit.
- Weakness: the graph only covers paths the developer anticipated.

**2. LLM-driven loop.**
- A loop sends the conversation and tool schemas to the model, runs any tool calls it returns, appends the results, and repeats until the model answers without a tool call.
- Examples:
  - Raw tool use in the Messages and Responses APIs.
  - Claude Agent SDK.
  - OpenAI Agents SDK.
  - Strands.
  - Pydantic AI.
  - LangChain `create_agent`.
- The hosted harnesses (Managed Agents, AgentCore harness, Agent Runtime) are this pattern run on the vendor's infrastructure.
- Multi-agent variants put the same loop at a higher level:
  - **Handoffs** (OpenAI Agents SDK, MAF): one agent passes control to another.
  - **Orchestrator-worker** (Anthropic Research, MAF Magentic-One).
  - **Group chat** (AutoGen lineage).
- Strengths: handles open-ended tasks, little code.
- Weakness: behaviour is harder to predict and bound. Cost and latency depend on how many turns the model chooses.

**3. Code as action.**
- Instead of one JSON tool call per turn, the model writes a short program that can call several tools, loop and branch. A sandbox runs it, and the output (including errors) goes back to the model.
- This is the CodeAct idea ([arXiv 2402.01030](https://arxiv.org/abs/2402.01030)).
- Examples:
  - smolagents `CodeAgent`.
  - browser-use's current REPL design.
  - Open Interpreter's original design.
  - Vendor code-execution tools when a model chains calls inside them.
- Strengths: fewer round trips, and composition that a single-call format cannot express.
- Weaknesses:
  - You must run untrusted model-written code. That is why sandbox providers (E2B, Daytona, Modal and others) now appear as first-class integrations in vendor SDKs.
  - The security boundary moves from "which tools may it call" to "what can this process reach".

**How they combine.**
- In practice the patterns nest. A graph node can contain an LLM loop, and an LLM loop can call a tool that runs code.
- The 2026 vendor products sit mostly in pattern 2 with sandboxes, which also enables pattern 3. Graph runtimes are offered alongside for workflows that need auditability.

---

## 8. What has declined, merged or been retired

Each item below is sourced in the sections above.

| Item | What happened | When |
| --- | --- | --- |
| IBM Agent Communication Protocol | Merged into A2A; repository archived | August 2025 |
| OpenAI Operator | Folded into ChatGPT agent | July to August 2025 (end date secondary) |
| Microsoft AutoGen | Repository archived, superseded by Microsoft Agent Framework | MAF announced October 2025, 1.0 April 2026 |
| Semantic Kernel | Declared superseded by Microsoft Agent Framework (repository not archived) | as above |
| Phidata | Renamed Agno | January 2025 |
| Google Project Mariner | Reported shut down, folded into Gemini Agent and Chrome auto browse | May 2026 (secondary) |
| Gemini 2.5 Computer Use model | Listed as shut down; computer use moved to Gemini 3-series models | 2026 |
| OpenAI Atlas browser | Retired in favour of ChatGPT Work | Announced July 2026 |
| OpenAI Assistants API | Sunset in favour of the Responses API | 26 August 2026 |
| ChatGPT agent mode | "No longer available"; replaced by Work | Date not stated |
| OpenAI Agent Builder and Evals (AgentKit) | Unavailable from 30 November 2026 | 2026 |
| Letta V1 API server | Retired to an archive branch; development moved to `letta-code` | 2026 |
| LangChain Open Deep Research | Repository archived | 2026 |
| LlamaIndex | Still released, but company focus moved to LlamaParse | 2026 |
| Open Interpreter | Pivoted to a Rust coding agent for low-cost models | 2026 |
| AutoGen classic API in AG2 | Moved to `ag2-classic` at AG2 v1.0 | 2026 |

For anyone choosing a stack, the lesson is in the "when" column. Products from the largest vendors were retired after 12 to 18 months. The standards that survived are the ones that were simple to adopt (AGENTS.md, Agent Skills) or that moved into neutral governance early (MCP, A2A).

---

## Loose ends

Nothing below is stated as fact in the body. Each needs a primary source before it goes into an article.

1. **Google Agent Engine to Agent Runtime.** The rename itself is confirmed in [07](07-google-agentic-ai.md) from Google's docs (review pass, 18 December 2026). Its date is not: 22 April 2026, when the platform was announced, or 14 May 2026.
2. **Atlas switch-off date (9 August 2026)** comes from secondary sources only. OpenAI's help article confirms the retirement but was not read for a date.
3. **ChatGPT agent retirement date.** The help page gives none.
4. **Operator end date (31 August 2025)** is secondary.
5. **Project Mariner shutdown date (4 May 2026)** is secondary. No Google primary source was found for the shutdown itself.
6. **Claude in Chrome general availability date.** The announcement says 26 August 2026, but a Claude Code "what's new" entry for late June 2026 also mentions general availability. This may be general availability for a different surface or plan. Unresolved.
7. **Microsoft Agent Framework 1.0 date.** Sources disagree between 2 and 3 April 2026.
8. **Microsoft Agent Harness and Foundry Hosted Agents general availability** is from InfoQ (secondary).
9. **AG-UI adoption list.** Beyond MAF (preview) and the AWS blog, the adoption list comes from AG-UI's own materials and secondary sources.
10. **agentgateway's AAIF join date** is not given anywhere found. The Agent Router join date (10 September 2026) is from the CSA note, which is secondary.
11. **goose** is reported to have moved to an `aaif-goose` GitHub organisation in April 2026. Unverified.
12. **Comet on iOS (18 March 2026)** comes from Wikipedia only. **The Amazon v. Perplexity lawsuit** status is from secondary sources only.
13. **AP2 governance.** Whether AP2 sits under any foundation, or remains Google-led, was not established.
14. **UCP governance and licence.** Whether UCP is foundation-governed or Google-led, and its licence, were not checked.
15. **OpenAI Agents SDK sandboxes in TypeScript.** The date TypeScript support arrived is unknown; the guide says beta.
16. **OpenAI managed harness / "Agents API".** The sandbox guide mentions an OpenAI-managed harness. Its name, availability and status (beta or GA) were not confirmed.
17. **Claude Agent SDK licence.** The GitHub repository reports MIT, while the documentation says use is governed by Anthropic's Commercial Terms. Which governs what (source code versus the bundled Claude Code binary) needs a definitive reading.
18. **AutoGen licence.** GitHub reports CC-BY-4.0 for `microsoft/autogen`. The code may be MIT with CC-BY-4.0 for documentation, as in other Microsoft repositories. Not checked file by file.
19. **CrewAI version.** Wikipedia's version figure did not match the GitHub release (1.15.52). GitHub was used.
20. **Adoption numbers are self-reported throughout:**
    - AGENTS.md: 60,000+ projects.
    - Agent Skills: 70+ platforms, about 1 million skills, about 280 million installs.
    - A2A: 150+ organisations.
    - AP2: 60+ organisations.
    - None was independently checked.
21. **Manus price ("more than $2 billion")** is WSJ reporting relayed by other outlets. The WSJ article itself was not read.
22. **Anthropic Managed Agents pricing** ($0.08 per session-hour) is from the April 2026 announcement and may have changed since. The current pricing page was not checked.
23. **Version numbers** in section 2 were read on 18 December 2026 and will go stale quickly.
24. **AP2 design.** The mandate-based design of AP2 was not read from the specification for this note.
25. **Agent Skills open-standard date (18 December 2025)** is from Simon Willison's write-up, not an Anthropic primary source.
