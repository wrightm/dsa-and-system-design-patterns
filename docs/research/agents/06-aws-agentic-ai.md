# AWS and agentic AI: the offering, the architecture and the strategy

This covers what Amazon Web Services (AWS) sells for building and running AI agents as of mid-December 2026: what each product is, how the main runtime (Amazon Bedrock AgentCore) works inside, how it compares with the other large vendors, and what AWS's own words say about its strategy. Agent frameworks in general are covered in document 02; this one goes deep on AWS only.

## How this was checked

- **Date:** 18 December 2026, two weeks after re:Invent 2026 (30 November to 4 December 2026).
- **Method:** each claim was checked against a primary source fetched that day, in this order of preference: AWS documentation (the AgentCore developer guide, its release notes and quotas page, the Bedrock user guide), AWS "What's New" posts, AWS blogs, product pages, and Amazon's own news site (aboutamazon.com). AWS blog pages were downloaded with `curl` and read as text, because the web-fetch tool returned only their navigation. Licences, star counts and creation dates of GitHub repositories were read with `gh api` that day; star counts will drift. The comparison with Google, Microsoft, OpenAI and Anthropic was checked against each vendor's own documentation, blogs and repositories, also on 18 December 2026.
- **What was not done:** nothing was deployed or run, and no price was tested against a bill. Every performance and adoption figure is AWS's own and is labelled as such. Press coverage was used only to find primary sources; where a claim rests on press coverage alone it is marked **(secondary)** or is in [Loose ends](#loose-ends).
- **Interpretation** is kept to section 5 and is labelled there. The layer map in section 1 is this document's own grouping, not one AWS publishes.

## Contents

1. [The offering in layers](#1-the-offering-in-layers)
2. [Product by product](#2-product-by-product)
3. [Inside AgentCore Runtime](#3-inside-agentcore-runtime)
4. [Comparison with Google, Microsoft, OpenAI and Anthropic](#4-comparison-with-google-microsoft-openai-and-anthropic)
5. [AWS's strategy as the sources show it](#5-awss-strategy-as-the-sources-show-it)
6. [Where OpenSearch fits](#6-where-opensearch-fits)
7. [References](#references)
8. [Loose ends](#loose-ends)

---

## 1. The offering in layers

AWS's agentic AI landing page lists its products flat, without layers: Amazon Ergo, Kiro, Amazon Bedrock AgentCore, AWS Security Agent (now under AWS Continuum), AWS DevOps Agent (now AWS Ops Agent), AWS FinOps Agent (preview), Amazon Connect, Amazon Nova Act, AWS Quick, and AI agents and tools in AWS Marketplace [1]. The page opens with a line from Swami Sivasubramanian: "At AWS, we're committed to being the best place to build the world's most useful AI agents" [1].

Andy Jassy's 2025 letter to shareholders (dated 9 April 2026) describes the AI stack in a sequence that maps well onto layers: "lower-cost inference (on our custom silicon, Trainium)", "high-performance inference with leading selection of frontier models (Bedrock)", "agent-building (Strands)", "scalable and secure agent environments (AgentCore)" and "turnkey agents for coding" [48]. The diagram below follows that sequence. The grouping is this document's own.

```mermaid
flowchart TB
    subgraph L4[Ready-made agents]
        direction LR
        K[Kiro IDE, CLI and autonomous mode]
        CO[AWS Continuum: security agents]
        OPS[AWS Ops Agent and FinOps preview]
        TR[AWS Transform]
        Q[AWS Quick]
        CON[Amazon Connect]
        NA[Amazon Nova Act service]
        MP[AWS Marketplace: third-party agents and tools]
    end
    subgraph L3[Runtime and infrastructure: Amazon Bedrock AgentCore]
        direction LR
        RT[Runtime] --- GW[Gateway] --- ID[Identity] --- MEM[Memory]
        OBS[Observability] --- POL[Policy] --- EV[Evaluations] --- REG[AWS Agent Registry]
        BR[Browser] --- CI[Code Interpreter] --- PAY[Payments] --- HAR[Harness]
    end
    subgraph L3b[Other managed harnesses on Bedrock]
        direction LR
        CMA[Claude Managed Agents for Bedrock, preview]
        OMA[Bedrock Managed Agents for OpenAI, preview]
        CLS[Bedrock Agents Classic, maintenance mode]
    end
    subgraph L2[Build tools]
        direction LR
        ST[Strands Agents SDK and Strands Box]
        ATK[Agent Toolkit for AWS and AWS MCP Server]
        AWSL[awslabs/mcp servers]
        CLI[AgentCore CLI and SDKs]
        GL[AWS Greenlight, preview]
    end
    subgraph L1[Models and inference: Amazon Bedrock]
        direction LR
        NOVA[Amazon Nova and Ergo]
        THIRD[Anthropic, OpenAI, Meta, Mistral, Qwen, DeepSeek and others]
        BGW[Bedrock Gateway and smart routing, gated preview]
    end
    SIL[Silicon: Trainium, Graviton]
    L4 --> L3
    L4 --> L2
    L3 --> L1
    L3b --> L1
    L2 --> L3
    L1 --> SIL
```

---

## 2. Product by product

Status is as of 18 December 2026. "GA" means generally available. "Licence" is given only for software you can download; managed services have no licence in that sense and are marked "proprietary service".

### 2.1 Models: Amazon Bedrock

| Item | What it is | Status | Open source? | Source |
|---|---|---|---|---|
| Amazon Bedrock | Managed inference over models from many providers. The user guide says "hundreds" of models [5]; the re:Invent 2026 recap says "more than 100" [3] | GA | Proprietary service | [5] |
| Amazon Nova | Amazon's own models. The catalogue lists Nova 2 Lite, Nova 2 Sonic, Nova 2.5 Sonic, Nova Multimodal Embeddings, and the first-generation Nova Micro, Lite, Pro, Canvas and Reel [5] | GA | Proprietary weights | [5] |
| Amazon Ergo (Ergo-1.0) | "A frontier open weight model for software engineering and agentic workflows": mixture-of-experts, 1.1 trillion total and 55 billion active parameters, 1M-token context, up to 128K output tokens. AWS states about 400 output tokens per second on Bedrock, and 2,200 in a "Turbo" mode in limited preview. Listed at $1 per million input tokens and $3 per million output tokens [6]. Announced 1 December 2026, served on Trainium3, and available in Kiro [2] | GA on Bedrock; Turbo in limited preview | Weights on Hugging Face under the "Amazon Ergo Open-Weights License", which allows commercial use and redistribution, but requires a separate agreement for model-as-a-service businesses above US$20 million in gross revenue over 12 months [6]. That is a custom licence, not an OSI-approved one | [6], [2] |
| Anthropic on Bedrock | Claude models from Claude 3 Haiku through the Claude 5.x family (Opus 5.5, Sonnet 5.5, Haiku 5.5 and others) [5] | GA | Proprietary weights | [5] |
| Open-weight third-party models | Among others: OpenAI gpt-oss-20b and 120b, Meta Llama 3.x and 4, Mistral, Qwen3, DeepSeek V3.x and R1, Google Gemma 3 and 4, Moonshot Kimi, MiniMax, NVIDIA Nemotron, Z.AI GLM [5] | GA (per catalogue) | Licences vary by model; not checked here | [5] |
| OpenAI proprietary models | GPT-5.x and GPT-6.x families, including the Daybreak security models made available on 1 December 2026 [5], [3] | GA (per catalogue) | Proprietary | [5], [3] |
| Amazon Bedrock Gateway | One place to tie every model request to a user or application (through Okta, Entra ID or IAM), set dollar budgets per user or group, and stop requests once a budget is reached; changes are logged in CloudTrail [3] | Gated preview (re:Invent 2026) | Proprietary service | [3] |
| Smart routing in Bedrock | Sends each request to a model chosen on price and performance. AWS reports "40 to 50% lower inference cost" in early results (vendor figure); in preview it routes among Anthropic and OpenAI models [3] | Gated preview | Proprietary service | [3] |
| Stateful guardrails in Bedrock Guardrails | Guardrails that judge each request together with the system prompt and session history, to catch attacks spread over several turns or hidden in tool results [3] | Gated preview | Proprietary service | [3] |

### 2.2 Bedrock Agents (now "Agents Classic") versus AgentCore

**Bedrock Agents** launched in November 2023 [8]. You configured an agent in the console or API: a model, "action groups" (OpenAPI or function schemas, optionally backed by Lambda), optional knowledge bases, and prompt templates for the pre-processing, orchestration, knowledge-base and post-processing stages. Bedrock ran the orchestration loop for you [7].

It has been renamed **Amazon Bedrock Agents Classic** and has been in **maintenance mode since 30 July 2026** [8]:

- It is closed to new customers. Accounts with no Bedrock Agents activity in the past 12 months get `AccessDeniedException` on `CreateAgent` and `InvokeInlineAgent` [8].
- Its model catalogue is frozen at 30 July 2026, and no new features are planned. There is "no planned end-of-life date" and no migration deadline [8].
- AWS recommends migrating to AgentCore: either the managed **harness** (configuration-based, the closest equivalent) or **code-defined agents** on AgentCore Runtime with "any framework (Strands, LangChain, OpenAI Agents SDK, Claude Agent SDK, or custom)" [8].
- The same page lists gaps honestly: stage-specific prompt overrides are "not directly replicated" in the harness, and routing-mode multi-agent collaboration is "not straightforward today" [8].

**Amazon Bedrock AgentCore** is the replacement. It was in preview from July 2025 and became GA on 13 October 2025 in nine Regions [10], [11]. AWS describes it as an agentic platform for building, deploying and operating agents "securely at scale using any framework and model" [9]. It is a set of services that can be used together or separately [9]:

| Component | What it does | Status (first preview, GA) | Source |
|---|---|---|---|
| Runtime | Serverless hosting for agents and tools, one microVM per session (section 3) | Preview Jul 2025, GA Oct 2025 | [10], [12] |
| Memory | Short-term (events within a session) and long-term memory (records extracted by strategies) | GA Oct 2025; episodic strategy Dec 2025 | [10], [18] |
| Gateway | Turns APIs, Lambda functions and existing MCP servers into MCP tools behind one endpoint | GA Oct 2025; OAuth three-legged (3LO) flow GA Apr 2026 | [10], [15] |
| Identity | Workload identities, token vault, inbound and outbound OAuth | GA Oct 2025; on-behalf-of token exchange Apr 2026 | [10], [17] |
| Code Interpreter | Sandboxed code execution | GA Oct 2025 | [9], [10] |
| Browser | Managed cloud browser for web-using agents | GA Oct 2025 | [9], [10] |
| Observability | OpenTelemetry-compatible traces, metrics and logs in CloudWatch | GA Oct 2025; cost visibility preview Dec 2026 | [19a], [4] |
| Policy | Rules evaluated on every tool call through Gateway, outside the agent's code. The docs describe a policy language called Dogwood, compatible with Cedar | Preview Dec 2025, GA Mar 2026 (13 Regions) | [10] |
| Evaluations | Built-in and custom evaluators over agent traces; 13 built-in evaluators at GA | Preview Dec 2025, GA Mar 2026; prices cut 10x (built-in) and 3x (custom) in Dec 2026 | [10], [3] |
| Harness | Configuration-based agent: declare model, tools and instructions, and AgentCore runs the loop | Preview Apr 2026, GA Jun 2026 | [10], [8] |
| AWS Agent Registry | A catalogue of agents, MCP servers and A2A endpoints across an organisation, with fleet view and quarantine | Preview Apr 2026, GA Aug 2026; fleet cost preview Dec 2026 | [10], [50], [3] |
| Optimization | Insights and recommendations, including A/B tests | Preview Apr 2026 | [10] |
| Payments | Agent payments with Coinbase and Stripe; agentic commerce with Stripe, PayPal and Amazon Pay added at re:Invent 2026 | Preview May 2026 | [10], [3] |

Other dated changes from the release notes [10]: the CLI reached v1.0 in October 2026; Runtime "Instances" (sessions on EC2 in your own account, up to 14 days, with GPUs) arrived in August 2026; and Runtime platform V2 (snapshot start, x86 support, 10 GB images) became the default in December 2026. AWS's open-source tooling for AgentCore includes `aws/agentcore-cli` and `aws/bedrock-agentcore-sdk-python`, both Apache-2.0 (checked with `gh api`).

On adoption, Amazon's re:Invent 2026 news page claims "tens of thousands" of AgentCore customers, and says deployments in the third quarter of 2026 were twice those of the previous three quarters combined [2]. These are AWS's own figures and were not independently checked.

### 2.3 Strands Agents

- **What it is:** an open-source SDK for building agents. It was launched on 16 May 2025 by Clare Liguori, who described an agent as a model, tools and a prompt run in an "agentic loop" [20]. AWS said Amazon Q Developer, AWS Glue and VPC Reachability Analyzer already used it internally [20]. Named contributors at launch included Anthropic, Meta, Accenture, PwC, Langfuse, mem0, Ragas and Tavily [20].
- **Design idea:** a September 2025 post by Arron Bailiss argues that "modern models are sophisticated enough to be their own orchestrators", so the model, not a hand-built graph, should decide the next step. The same post accepts that structured workflows still have a place, for example for compliance [21].
- **Multi-agent patterns:** the docs offer agents as tools, swarm, graph, workflow and A2A [23].
- **Repository and licence:** `strands-agents/harness-sdk` (the old `sdk-python` repository redirects there), Apache-2.0, created 14 May 2025, about 9,500 stars on 18 December 2026 [22].
- **Languages and packages:** Python (`strands-agents` on PyPI) and TypeScript (`@strands-agents/sdk` on npm), with Rust as a developer preview [22], [23].
- **Newer pieces:**
  - **Strands Box:** an open-source sandbox that checks every file path, command, HTTP request and MCP tool call against a policy. It is in preview on AgentCore Runtime [3], [10].
  - **Strands Stash:** an open-source workspace announced at re:Invent 2026. It stores large tool results outside the model's context and passes the model a preview and a path instead [3].

### 2.4 Amazon Nova Act

- **What it is:** an AWS service for building and running fleets of agents that automate browser and UI workflows. It is powered by "a custom Nova 2 Lite model" [24].
- **History:** research preview in January 2025, limited preview in July 2025, and GA on 2 December 2025, at launch in US East (N. Virginia) only [25].
- **How you use it:** a no-code playground, an IDE extension, and a Python SDK. Agents can be deployed to AgentCore [24], [25].
- **Reliability claim:** AWS claims "over 90% task reliability" (vendor figure) [25].
- **Open source:** the SDK is in `aws/nova-act`, licensed Apache-2.0 (`gh api`). The service and model are proprietary.

### 2.5 Kiro (and the end of Amazon Q Developer in the IDE)

- **What it is:** an agentic IDE and CLI built around **spec-driven development**. A feature spec produces `requirements.md`, `design.md` and `tasks.md`; a bugfix spec produces `bugfix.md` in place of the requirements file. The work runs through requirements, design and tasks phases, and the docs also cover property-based tests and tasks run in parallel "waves" [28].
- **Status:** preview from July 2025, GA on 17 November 2025 [27]. Paid plans include Pro, Pro+ and Power [27], [29].
- **Licence:** the public `kirodotdev/Kiro` repository is used as an issue tracker, and no statement that Kiro itself is open source was found. Treat Kiro as proprietary (see Loose ends).
- **Kiro autonomous agent:**
  - Announced on 2 December 2025 as one of three "frontier agents" [31].
  - Now offered as "autonomous mode" in Kiro on the web, running in an isolated cloud sandbox in US East (N. Virginia) and Frankfurt [29].
  - No GA announcement was found.
- **Kiro Crew:**
  - An open-source orchestrator (`kirodotdev/KiroCrew`, Apache-2.0) that runs several agents over the Agent Client Protocol (ACP) on the Kiro CLI, on your own machine or a remote one. Announced 4 August 2026 [30].
  - At re:Invent 2026 AWS added a shared Kiro Crew workspace and a shared licence covering Kiro and AWS Quick [2].
- **Amazon Q Developer in the IDE:**
  - The IDE plugins reach end of support on **30 April 2027**, and AWS points users to Kiro [37], [38].
  - The Q Developer command-line tool has already been rebranded as the Kiro CLI [27].
  - Q Developer in the AWS console and in chat apps is not covered by the end-of-support notice [37].

### 2.6 The "frontier agents": Kiro autonomous agent, Continuum and Ops Agent

On 2 December 2025 Amazon announced three "frontier agents" [31]: the Kiro autonomous agent, AWS Security Agent and AWS DevOps Agent. It described them as autonomous, scalable, and able to run for hours or days. Two of them have since been renamed or folded into other products:

| Then | Now | Dates | Source |
|---|---|---|---|
| AWS DevOps Agent | **AWS Ops Agent**, renamed 2 December 2026. Gained "Specialists" (Networking in preview), Code Change Risk Analysis (GA) and "Constellations" the same day. MCP and A2A remote endpoints since 12 June 2026. FinOps Agent is a preview specialist | GA 30 March 2026 per the user guide | [33], [1] |
| AWS Security Agent | Folded into **AWS Continuum**, announced 17 June 2026. At re:Invent 2026: Continuum for agents (gated preview), Continuum for threats (gated preview), software supply chain (preview), and continuous penetration testing (GA) | GA blog dated 31 March 2026 | [34], [2], [32] |
| Kiro autonomous agent | Autonomous mode in Kiro on the web | Preview; no GA found | [29] |

The GA blog post for the security and operations agents, dated 31 March 2026, now uses the new names ("AWS Continuum on-demand penetration testing and AWS Ops Agent"), so it appears to have been edited after the renames [32].

### 2.7 AWS Quick (formerly Amazon Quick Suite; successor to Amazon Q Business)

- **Launch:** Amazon Quick Suite was announced in October 2025 as an "agentic AI-powered workspace" [40]. AWS's Amazon Q Business pages call it the next step on from Q Business **(search summary only; page not opened)**.
- **Name:** the product page is now headed "AWS Quick, the AI workspace built only for work" [39].
- **What it does:** chat, "flows" for repeatable tasks, research reports drawn from documents, data and the web, and, in the Enterprise plan, "human-in-the-loop orchestration across UIs, APIs, and teams" [39].
- **Plans:** Free, Plus and Max for individuals; Essentials, Professional and Enterprise for organisations [39].
- **Proactive capabilities:** in early access [39].
- **Agent Registry:** its fleet view covers agents running in Amazon Quick [3].

### 2.8 AWS Transform

- **What it is:** agentic AI for migrating and modernising infrastructure, mainframe, Windows and .NET, VMware, and custom code (Java, Node.js and Python upgrades) [41].
- **History:**
  - Previewed at re:Invent 2024 as "Amazon Q Developer transformation capabilities" [42].
  - Transform for mainframe and Transform for VMware became GA in May 2025 [43], [42].
  - Transform custom became GA on 1 December 2025 [44a].
- **re:Invent 2026:**
  - A mainframe **build agent** is in preview. Teams can start and follow its build from "Kiro, Claude Code, OpenAI Codex, Cursor, Devin, or any MCP-compatible coding agent" [41].
  - Amazon's news page also announced Cognition's Devin inside AWS Transform [2].
- **Licence:** a proprietary service.

### 2.9 AI agents and tools in AWS Marketplace

- **Launch:** announced 16 July 2025 at AWS Summit New York [45].
- **What is listed:** software with embedded agents, pre-built agents, agent tools (including MCP servers, knowledge bases and guardrails), agent development solutions, and professional services [44].
- **AgentCore link:** selected listings can be deployed on AgentCore Runtime and connected through AgentCore Gateway [44].
- **Buying:** through an AWS account, with pay-as-you-go, contract and private-offer pricing. Some listings are paid per request through x402 [44].
- **Size:** the page claims "thousands" of listings (vendor figure) [44].

### 2.10 AWS MCP servers and the Agent Toolkit for AWS

- **awslabs/mcp:** AWS Labs' collection of open-source MCP servers. Apache-2.0, about 10,000 stars, 63 server directories under `src/` on 18 December 2026 (`gh api`) [35]. Examples include the AWS API, AWS documentation, AWS Knowledge, Bedrock Knowledge Base retrieval and AgentCore servers.
- **Agent Toolkit for AWS:** announced 6 May 2026 as the successor to the AWS Labs MCP servers [36].
  - It is built around a fully managed **AWS MCP Server**, which is GA in US East (N. Virginia) and Frankfurt.
  - It ships more than 40 "skills" and three plugins (AWS Core, Data Analytics, Agents), at no additional charge [36].
  - The Bedrock Agents Classic migration skill ships in this toolkit [8].

### 2.11 Other agent-related launches at re:Invent 2026

All of these come from Amazon's re:Invent 2026 news page [2] and the AWS Machine Learning blog recap [3]:

- **AWS Greenlight (preview, 1 December 2026):**
  - An automated-reasoning service that turns rules written in natural language into deterministic rules [47].
  - The rules are enforced "outside the agent's harness", deployed to Strands Box, and checked against every agent action [47].
  - It is offered as a Kiro "power" and as a plugin for Claude Code and Codex [47].
- **AWS IAM for agents (preview):** gives each agent its own identity. That identity shows in the agent's Agent Registry record [3].
- **Claude Managed Agents for Amazon Bedrock (preview):**
  - Anthropic's agent harness for Claude, run as a managed service on Bedrock [3], [46].
  - Model interactions and session data stay within AWS, and access is through IAM [3], [46].
  - It has no extra charge beyond Bedrock model rates and the AWS resources used, per the AWS blog **(search summary; see Loose ends)** [46].
- **Amazon Bedrock Managed Agents for OpenAI (existing preview):** the equivalent for OpenAI's Codex harness [3].
- **Third-party guardrails in AgentCore Policy:** Check Point, Netskope, Rubrik, SentinelOne and Zscaler, with CrowdStrike "coming soon" [3].
- **AWS AI Factories:** now offer Claude and OpenAI models through Bedrock on customer premises [3].
- **Simplified external tool integration for the AgentCore harness (preview):** a catalogue of connectors including GitHub, Atlassian, Stripe, PagerDuty, Linear and Zapier [3].
- **AWS Context:** named on Amazon's pages as a source of graphs that Greenlight can use to infer rules [47]. It was not otherwise checked (see Loose ends).

---

## 3. Inside AgentCore Runtime

This section is the closest look at how AWS runs an agent. Every number comes from the AgentCore developer guide as fetched on 18 December 2026. Quotas are defaults and many can be raised.

### 3.1 The unit of isolation is the session

- **One microVM per session:** each user session runs in its own microVM, with isolated CPU, memory and filesystem [12].
- **Teardown:** when a session ends, the microVM is terminated and its memory is sanitised [12].
- **What this rules out:** one user's session cannot read another's in-memory state, even when both run the same agent.
- **Session IDs:** a session is named by an ID that the caller supplies, at least 33 characters long [12].
  - MCP clients carry it in the `Mcp-Session-Id` header.
  - HTTP, A2A and AG-UI callers carry it in `X-Amzn-Bedrock-AgentCore-Runtime-Session-Id` [12].

```mermaid
sequenceDiagram
    participant C as Client
    participant R as AgentCore Runtime
    participant VM as microVM (one per session)
    participant G as Gateway / Identity
    C->>R: InvokeAgentRuntime (session ID, SigV4 or JWT)
    R->>VM: start from snapshot (V2) or reuse live session
    VM->>G: tool call (MCP) with workload identity
    G-->>VM: result (credentials added by Gateway)
    VM-->>C: streamed response
    Note over VM: idle 15 min (default) or 8 h max lifetime
    R->>VM: terminate and sanitise memory
```

### 3.2 Session lifetime and limits

| Limit | Value | Source |
|---|---|---|
| Idle timeout | Default 15 minutes; configurable through `LifecycleConfiguration` | [12] |
| Maximum lifetime (microVM) | Default and maximum 8 hours | [12], [14] |
| Maximum lifetime (Runtime "Instances" on EC2) | Up to 14 days | [12], [10] |
| Synchronous request timeout | 15 minutes | [14] |
| Streaming | Up to 60 minutes | [14] |
| Asynchronous work | Up to 8 hours on microVMs, signalled by the agent's `/ping` endpoint returning `HealthyBusy` | [13], [14] |
| Request payload | 100 MB | [14] |
| Active sessions per account | 5,000 in US East (N. Virginia) and US West (Oregon); 2,500 elsewhere | [14] |
| New sessions per second | 25 | [14] |
| Data-plane requests per second | 1,000 | [14] |
| Container image size | 2 GB on platform V1, 10 GB on V2 | [14] |
| Session storage (persistent filesystem) | 1 GB | [14] |

### 3.3 Compute shape and platform V2

- **Default size:** 2 vCPU and 8 GB. Resource configurations range from 0.25 vCPU with 1 GB up to a peak of 8 vCPU with 32 GB, and a session can burst to four times its baseline [13].
- **Architecture:** ARM64 by default. x86_64 is available only on platform V2 [13].
- **Platform V2 (the default since December 2026):**
  - Starts each session from a snapshot of the initialised agent, to make cold starts consistent [13], [3].
  - Pins sessions to users [13].
  - Scales idle agents to zero [3].
- **Billing:** per second of active use. CPU is not billed during I/O wait. Memory is billed while held, and V2 reclaims idle memory after 120 seconds [19].
  - Arm V2 rates on demand are $0.1276 per vCPU-hour and $0.0169 per GB-hour [19].
  - A committed baseline is cheaper [19].
- **Why the I/O-wait rule matters:** an agent spends much of its time waiting for a model to respond.

### 3.4 Framework and model agnosticism

- **Frameworks:** Runtime hosts agents written with CrewAI, LangGraph, LlamaIndex, Google ADK, OpenAI Agents SDK, Strands, or none [9].
- **Models:** an agent can use any model, inside or outside Bedrock [9].
- **What Runtime expects:** a container image, or code uploaded directly since November 2025 [10], that answers on the protocol you choose: HTTP, MCP, A2A or AG-UI [12], [10].
- **Versions:** deployments are versioned, and a `DEFAULT` endpoint points at the current version [13].
- **The two paths:** the Agents Classic migration guide states the same split. Use the harness when you want AWS to run the loop, or bring your own framework and "own the loop yourself" [8].

### 3.5 Gateway: APIs and Lambda as MCP tools

Gateway gives an agent one MCP endpoint that fronts many tools [15], [16]:

- **Target types:**
  - **MCP targets:** OpenAPI specifications, Smithy models, Lambda functions, API Gateway stages and existing MCP servers. All of them are combined into one virtual MCP server.
  - **HTTP targets:** passthrough, including to A2A agents and other Runtime agents.
  - **Inference targets:** model routing.
- **Built-in integration templates:** Salesforce, Slack, Jira, Asana and Zendesk.
- **Roles the docs list:** security guard, protocol translation, composition of several APIs into one tool, secure credential exchange, semantic tool selection (search over large tool sets), and infrastructure management.
- **Policy:** AgentCore Policy intercepts every tool call that passes through Gateway [10].
- **Limits:** invocation timeout 15 minutes, tool payload 6 MB [14]. MCP sessions through Gateway default to 1 hour and can last up to 8 hours [10].
- **Pricing:** per call: $0.005 per 1,000 invocations and $0.025 per 1,000 search calls [19].

### 3.6 Identity: inbound and outbound auth, delegated access

- **Inbound:** callers authenticate with IAM SigV4 or with OAuth/JWT from an identity provider such as Cognito, Okta, Microsoft Entra ID or Auth0 [13], [17].
- **Workload identity:** each agent gets one, with an ARN [17].
- **Token vault:** outbound credentials are kept in a vault encrypted with KMS [17].
- **Outbound OAuth flows:**
  - **Client credentials (two-legged, 2LO):** for machine-to-machine calls where the agent acts as itself.
  - **Authorization code (three-legged, 3LO):** for user-delegated access, where the user consents and the agent acts on the user's behalf.
  - Built-in providers include Google, GitHub, Slack, Salesforce and Atlassian [17].
- **SDK support:** the SDK decorators `@requires_access_token` and `@requires_api_key` fetch credentials from the vault at call time [17].
- **On-behalf-of token exchange:** since April 2026 [10].
- **Design point:** credentials are added outside the agent's code, so the agent process never holds long-lived secrets. The re:Invent 2026 recap says the same of Gateway: "the agent never holds them" [3].
- **Pricing:** Identity is free when used through Runtime or Gateway [19].

### 3.7 Memory strategies

- **Short-term memory:** raw events, one per turn, written with `CreateEvent` [18].
  - Events expire after a configurable 7 to 365 days [14].
- **Long-term memory:** records extracted from those events by **strategies**, which run automatically on new events. "If no strategies are specified, long-term memory records will not be extracted" [18].
- **The three kinds of strategy [18]:**
  - **Built-in:** AgentCore does extraction and consolidation with its own algorithms.
  - **Built-in with overrides:** you change the prompts and the model, which is invoked in your account.
  - **Self-managed:** you run the extraction pipeline yourself.
- **The built-in strategies [18a]:**
  - Semantic (facts)
  - User preference
  - Summary
  - Episodic: added in December 2025, it records episodes and reflects on them across episodes [10]
- **Extraction throughput:** 150,000 tokens per minute by default [14].
- **Pricing:** short-term memory is priced per GB ingested and retrieved; long-term memory per 1,000 records stored and per 1,000 retrievals [19].
- **Backing store:** AWS does not say which store holds memory (see section 6 and Loose ends).

### 3.8 Observability on OpenTelemetry

- **Format:** AgentCore "emits telemetry data in a standardized OpenTelemetry (OTEL)-compatible format" [19a].
- **Storage:** metrics, spans and logs all go to Amazon CloudWatch [19a].
- **Built-in metrics:** session count, latency, duration, token usage and error rate [19a].
- **Dashboard:** CloudWatch offers a trace dashboard for Runtime agents only [19a].
- **Audit:** CloudTrail covers API activity for Gateway and Agent Registry [19a].
- **Custom data:** you can instrument your own code to add spans and metrics [19a].
- **Agents outside Runtime:** Evaluations accept OpenTelemetry and OpenInference spans, so agents running on Lambda, EKS or outside AWS can be evaluated too [10].
- **Cost visibility (preview, December 2026):** an estimated dollar cost per session and per agent, which can be published as CloudWatch metrics with alarms [3], [4].
- **Pricing:** billed at CloudWatch rates, not as a separate AgentCore item [19].

---

## 4. Comparison with Google, Microsoft, OpenAI and Anthropic

The table below compares like with like as far as possible. Names change often (Google and OpenAI both renamed or withdrew products in 2026), so check the cited page before relying on a row. The competitor facts were gathered from each vendor's documentation on 18 December 2026 [C1]–[C20].

| | AWS | Google | Microsoft | OpenAI | Anthropic |
|---|---|---|---|---|---|
| **Open agent SDK** | Strands Agents: Python, TypeScript, Rust preview; Apache-2.0 [22] | Agent Development Kit (ADK): Python, TypeScript, Go, Java, Kotlin; Apache-2.0; ADK 2.0 released [C1], [C2] | Microsoft Agent Framework: .NET and Python; MIT; 1.0 GA in April 2026; merges Semantic Kernel and AutoGen, and AutoGen is archived [C3], [C4] | OpenAI Agents SDK: Python, JS/TS; MIT [C5] | Claude Agent SDK: Python, TypeScript; use governed by Anthropic's Commercial Terms (the Python repository carries an MIT licence file; the TypeScript one does not). Not straightforwardly open source [C6] |
| **Managed runtime** | AgentCore Runtime: microVM per session, 8 h (or 14 days on Instances); GA Oct 2025 [12], [11] | Agent Runtime (formerly Vertex AI Agent Engine) in the Gemini Enterprise Agent Platform, announced April 2026 [C7], [C8] | Foundry Agent Service in Microsoft Foundry: prompt agents and hosted agents in per-session VM sandboxes; the hosted agents' GA status is not stated in the docs [C9], [C10] | Agents API (a managed Codex harness with hosted sandboxes): public beta since September 2026. Agent Builder was withdrawn from 30 November 2026 [C11], [C12], [C13] | Claude Managed Agents: public beta since April 2026; cloud or self-hosted sandboxes [C14], [C15] |
| **Hosts other vendors' frameworks or models** | Yes: runtime accepts any framework or model; Claude and OpenAI harnesses offered as managed services on Bedrock (preview) [9], [3] | ADK and the runtime are model-agnostic per Google; Claude is in Model Garden [C1], [C7] | Hosted agents can run the Claude Agent SDK; Claude models in Foundry [C9], [C18] | SDK can call other models; runtime is OpenAI's harness [C5], [C11] | Managed Agents also on Bedrock and on the Anthropic-managed Google Cloud offering; not on Microsoft Foundry [C15], [C17], [C18] |
| **MCP** | Gateway turns APIs into MCP tools; Runtime hosts MCP servers; managed AWS MCP Server [15], [36] | Yes (ADK, platform MCP server) [C1], [C8] | Yes (Toolbox managed MCP endpoint) [C9] | Yes (SDK and Agents API) [C5], [C11] | Yes (SDK and Managed Agents) [C6], [C15] |
| **A2A** | Runtime protocol; Gateway HTTP targets; Agent Registry lists A2A endpoints; Ops Agent exposes A2A [12], [16], [50], [33] | Yes; Google created A2A; Agent Registry supports A2A v1.0 (GA June 2026) [C1], [C8] | A2A v1.0 GA in Foundry; hosted-agent passthrough in preview [C9], [C10] | Not native in the SDK docs; a feature request is open **(secondary)** [C5], [C16] | No first-party support found [C6], [C15] |
| **Memory** | AgentCore Memory: short-term events plus strategy-based long-term records [18] | Memory Bank and Sessions [C8] | Session state store and memory tools [C9], [C10] | SDK Sessions; Agents API sessions [C5], [C11] | Built-in memory and stateful sessions [C14], [C15] |
| **Identity** | AgentCore Identity: workload identity, token vault, 2LO/3LO, on-behalf-of exchange; IAM for agents (preview) [17], [3] | Agent Identity [C8] | A Microsoft Entra identity per agent; on-behalf-of [C9] | No separate product found | Credential vaults, scoped permissions [C14] |
| **Policy and guardrails** | AgentCore Policy (outside agent code), Bedrock Guardrails, third-party guardrails, Greenlight (preview) [10], [3], [47] | Agent Gateway, Model Armor [C7], [C8] | Guardrails, content filters, RBAC [C9] | SDK guardrails [C5] | SDK permissions and hooks [C6] |
| **Observability** | OpenTelemetry-compatible, into CloudWatch [19a] | Agent Observability (GA June 2026) [C8] | OpenTelemetry tracing into Application Insights [C9] | SDK tracing [C5] | Tracing in the Claude Console [C14] |
| **Runtime pricing (broad)** | Per second of active CPU (not billed in I/O wait) and memory; Arm V2 $0.1276/vCPU-h, $0.0169/GB-h [19] | $0.085/vCPU-h, $0.009/GiB-h from June 2026, per a Google-hosted price sheet [C20] | Hosted agents: vCPU-hour and GiB-hour on allocated resources; no rates published on the page [C19] | No extra Agents API fee: tokens, tools and sandbox container rates [C12] | Tokens plus $0.08 per session-hour of active runtime [C14] |

Points worth noticing from the table, without ranking anyone:

- **Runtime design:** all five now offer a managed runtime with per-session sandboxes. The differences are in session length, what runs inside (your own container, or the vendor's harness), and how compute is metered.
- **Hosting other vendors:** AWS and Microsoft both host other vendors' agent harnesses or SDKs. Google, OpenAI and Anthropic each centre on their own SDK, although Anthropic's managed agents also run on AWS and on Google Cloud.
- **Protocols:** MCP is universal. A2A is supported by AWS, Google and Microsoft, but not natively by OpenAI or Anthropic as far as their docs show.

---

## 5. AWS's strategy as the sources show it

This section separates **what AWS says** (with sources) from **interpretation** (labelled).

### 5.1 What AWS says

- **Agents as the main users of the cloud:** at re:Invent 2026, AWS CEO Matt Garman "called agents the new super users of AWS". He framed cost, trust and security as what "keeps them from moving past the pilot stage" [3]. That is AWS's own paraphrase in its recap; press coverage quotes similar wording **(secondary)**.
- **The full stack, from chips up:** Jassy's 2025 letter lists AWS's AI layers from Trainium through Bedrock, Strands and AgentCore to turnkey agents such as Kiro [48]. It says Bedrock, "AWS's primary (and very fast-growing) inference service, runs most of its inference on Trainium" [48].
- **Any framework, any model:** AgentCore is described as working "using any framework and model" [9]. The Agents Classic migration guide names the Claude Agent SDK and the OpenAI Agents SDK as supported paths [8].
  - At re:Invent 2026 AWS added managed versions of Anthropic's and OpenAI's harnesses on Bedrock (preview) [3].
  - It also released Amazon Ergo with downloadable weights [6].
- **Protocols:**
  - MCP runs throughout: Gateway's job is to produce MCP tools, Runtime hosts MCP servers, and AWS's own developer tooling is a managed MCP server [15], [36].
  - A2A is a first-class Runtime protocol and an Agent Registry entry type [12], [50].
  - AG-UI is supported for front ends [12].
- **Governance outside the agent:** Policy, third-party guardrails, Strands Box, Greenlight and Gateway credential injection are all presented as controls "outside the agent's code, so agents can't bypass it" [3], [47].
- **Consolidation of older products:**
  - Bedrock Agents became "Classic" and closed to new customers [8].
  - Q Developer's IDE plugins are being retired in favour of Kiro [37].
  - DevOps Agent and Security Agent were renamed and folded into Ops Agent and Continuum [33], [34].
  - The AWS Labs MCP servers are being succeeded by the Agent Toolkit [36].
- **Pricing in broad terms:**
  - AgentCore is consumption-priced with no upfront commitment [9], [19].
  - Runtime bills active CPU per second, and not during I/O wait [19].
  - Gateway, Memory and Evaluations are metered per call or record [19].
  - Identity is free inside Runtime and Gateway [19].
  - Agents Classic had no charge of its own beyond models and resources [8].
  - Evaluation prices were cut 10x and 3x at re:Invent 2026 [3].
  - Cost visibility and Bedrock Gateway budgets are framed as answers to unpredictable agent spend [3].

### 5.2 Interpretation (not stated by AWS)

- **A place to run, not a framework to win:** AWS appears to be positioning AgentCore as the place to run agents built with anyone's framework, rather than requiring Strands. Strands is open source and Apache-2.0, and the managed harness and Claude/OpenAI harnesses sit alongside it. The money is in runtime, inference and governance, which are metered whichever framework is used.
- **Treating agents like workloads:** the 2026 launches lean heavily on cost and governance: fleet views, budgets, quarantine, policy and identity. That suggests AWS sees the next obstacle as operating many agents safely, not building one. This matches how AWS has historically sold infrastructure: identity, metering and audit first.
- **A shrinking product list:** the renaming and folding of 2026 (Classic, Q Developer to Kiro, DevOps Agent to Ops Agent, Security Agent to Continuum) reads as a narrowing of the agent portfolio into fewer, broader brands. Expect further renames; check names before citing them.
- **Ergo against vendor lock-in:** Ergo's open weights are a hedge against dependence on third-party frontier models, but its licence is custom and restricts large model-as-a-service resellers. It is open-weight, not open source.

---

## 6. Where OpenSearch fits

OpenSearch matters to this repo's weekend work, so this section maps where it meets AWS's agent stack. Findings were checked against the Bedrock and OpenSearch documentation and release notes on 18 December 2026.

### 6.1 Vector store for Bedrock Knowledge Bases

- **Supported stores:** if you bring your own vector store to a Bedrock Knowledge Base, the supported list includes OpenSearch Serverless and OpenSearch managed clusters. The others are S3 Vectors, Aurora PostgreSQL, Neptune Analytics, Pinecone, Redis Enterprise Cloud and MongoDB Atlas [O1].
- **OpenSearch-specific rules [O1]:**
  - Only the two OpenSearch options support binary vectors.
  - The index must use the `faiss` engine, not `nmslib`.
  - A managed domain needs engine 2.13 or later (2.16 or later for binary vectors) and must have public access, not a VPC.
- **Managed Knowledge Base:** the newer **Bedrock Managed Knowledge Base** does not name its store. It describes an "auto-scaling datastore … managed completely by Bedrock" [O2]. Do not assume it is OpenSearch.
- **S3 Vectors:** S3 Vectors and OpenSearch connect in two ways [O3], [O4]:
  - an S3 vector engine for managed domains
  - an import into OpenSearch Serverless through OpenSearch Ingestion

### 6.2 OpenSearch as agent memory

- **ML Commons agentic memory:** experimental in OpenSearch 3.2, and shipped as "persistent agentic memory" in 3.3. It stores memory in OpenSearch indices [O5], [O6].
- **With Strands:** an OpenSearch tutorial shows Strands agents using that memory through tools you write yourself (OpenSearch 3.7 or later). No built-in OpenSearch memory provider in Strands was found [O7].
- **AgentCore Memory:** AWS does not document which store backs it [18].

### 6.3 OpenSearch's own agent features (ML Commons)

- **Agent framework (from 2.13):** flow, conversational flow and conversational agents [O8].
- **Plan-execute-reflect agent:** 3.0 [O8].
- **MCP:**
  - 3.0 added experimental MCP support: a server inside the cluster, and connectors to outside MCP servers [O6].
  - 3.3 moved the server to the Streamable HTTP transport. It is off by default, behind `plugins.ml_commons.mcp_server_enabled` [O9].
- **Agentic search:** experimental in 3.2 and GA in 3.3 [O6], [O10].
- **A2A:** not shipped; an RFC is open in ml-commons [O11].

### 6.4 The OpenSearch MCP server and Amazon OpenSearch Service

- **opensearch-mcp-server-py:** `opensearch-project/opensearch-mcp-server-py` is Apache-2.0. Its latest release is 0.12.0, from 17 September 2026 (`gh api`) [O12].
  - AWS documents a console template that deploys it on AgentCore Runtime with Cognito OAuth [O13].
  - AWS points to it for domains inside a VPC [O14].
- **Agent Toolkit skill:** the Agent Toolkit for AWS gained an `amazon-opensearch-service` skill on 15 July 2026, served by the managed AWS MCP Server, which reaches public endpoints only [O14].
- **Agentic features in Amazon OpenSearch Service:**
  - Agentic search, for version 3.3 or later: 25 November 2025 [O15].
  - Agentic chat, an Investigation Agent and agent memory in OpenSearch UI: 31 March 2026 [O16].
- **awslabs/mcp:** it has no OpenSearch server; the nearest is the Bedrock Knowledge Base retrieval server [35].

### 6.5 Governance

- **The project:** OpenSearch has been governed by the OpenSearch Software Foundation under the Linux Foundation since 16 September 2024. AWS, SAP and Uber were the premier members at launch [O17].
- **The AWS product:** Amazon OpenSearch Service is a separate AWS product built on the project.
- **Why it matters here:** this is the reason upstream work in this repo goes to the OpenSearch project, not to AWS.

---

## References

AWS: overview, strategy and re:Invent 2026

- [1] AWS, "Agentic AI" landing page. https://aws.amazon.com/ai/agentic-ai/
- [2] Amazon, "AWS re:Invent 2026: AI news and updates" (updated 4 December 2026). https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates
- [3] P. Do, "re:Invent 2026 recap: control AI costs and govern agent fleets with Amazon Bedrock, AgentCore and Strands", AWS Machine Learning Blog, 14 December 2026. https://aws.amazon.com/blogs/machine-learning/reinvent-2026-recap-control-ai-costs-and-govern-agent-fleets-with-amazon-bedrock-agentcore-and-strands/
- [4] AWS What's New, AgentCore agent and fleet cost visibility (December 2026). https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/
- [47] Amazon, "AWS Greenlight" announcement, 1 December 2026. https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents
- [48] A. Jassy, "2025 letter to shareholders", 9 April 2026. https://www.aboutamazon.com/news/company-news/amazon-ceo-andy-jassy-2025-letter-to-shareholders

Bedrock and models

- [5] Amazon Bedrock User Guide, "Models at a glance". https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html
- [6] AWS, "Amazon Ergo". https://aws.amazon.com/products/ergo/
- [7] Amazon Bedrock User Guide, "Automate tasks in your application using AI agents". https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html
- [8] Amazon Bedrock User Guide, "Amazon Bedrock Agents Classic maintenance mode". https://docs.aws.amazon.com/bedrock/latest/userguide/agents-classic-maintenance-mode.html
- [46] AWS Machine Learning Blog, "Introducing Claude Managed Agents for Amazon Bedrock (preview)". https://aws.amazon.com/blogs/machine-learning/introducing-claude-managed-agents-for-amazon-bedrock-preview/

Amazon Bedrock AgentCore

- [9] AgentCore Developer Guide, "What is Amazon Bedrock AgentCore?". https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html
- [10] AgentCore Developer Guide, "Release notes". https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/release-notes.html
- [11] AWS What's New, "Amazon Bedrock AgentCore is now generally available" (October 2025). https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available
- [12] AgentCore Developer Guide, Runtime sessions. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html
- [13] AgentCore Developer Guide, "How AgentCore Runtime works". https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-how-it-works.html
- [14] AgentCore Developer Guide, quotas. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/bedrock-agentcore-limits.html
- [15] AgentCore Developer Guide, Gateway. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway.html
- [16] AgentCore Developer Guide, Gateway supported targets. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-supported-targets.html and https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/gateway-targets-mcp.html
- [17] AgentCore Developer Guide, Identity key features. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/key-features-and-benefits.html and https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html
- [18] AgentCore Developer Guide, "Memory strategies". https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-strategies.html
- [18a] AgentCore Developer Guide, built-in memory strategies. https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/built-in-strategies.html
- [19] AWS, "Amazon Bedrock AgentCore pricing". https://aws.amazon.com/bedrock/agentcore/pricing/
- [19a] AgentCore Developer Guide, "Observability, audit logging, and tracing for your agents". https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html
- [50] AWS What's New, AWS Agent Registry generally available (August 2026). https://aws.amazon.com/about-aws/whats-new/2026/08/aws-agent-registry-generally-available

Strands, Nova Act, Kiro

- [20] C. Liguori, "Introducing Strands Agents, an Open Source AI Agents SDK", AWS Open Source Blog, 16 May 2025. https://aws.amazon.com/blogs/opensource/introducing-strands-agents-an-open-source-ai-agents-sdk/
- [21] A. Bailiss, "Strands Agents and the model-driven approach", AWS Open Source Blog, 12 September 2025. https://aws.amazon.com/blogs/opensource/strands-agents-and-the-model-driven-approach/
- [22] GitHub, `strands-agents/harness-sdk`. https://github.com/strands-agents/harness-sdk
- [23] Strands Agents documentation. https://strandsagents.com/
- [24] AWS, "Amazon Nova Act". https://aws.amazon.com/nova/act/
- [25] AWS What's New, "Build agents to automate production UI workflows with Amazon Nova Act (GA)" (December 2025). https://aws.amazon.com/about-aws/whats-new/2025/12/build-automate-production-ui-workflows-nova-act
- [27] Kiro blog, "Kiro is generally available", 17 November 2025. https://kiro.dev/blog/general-availability/
- [28] Kiro docs, "Specs". https://kiro.dev/docs/specs/
- [29] Kiro, "Autonomous agent". https://kiro.dev/autonomous-agent
- [30] Kiro blog, "Introducing Kiro Crew", 4 August 2026. https://kiro.dev/blog/introducing-kiro-crew/

Ready-made agents and other products

- [31] Amazon, "Amazon frontier agents", 2 December 2025. https://www.aboutamazon.com/news/aws/amazon-ai-frontier-agents-autonomous-kiro
- [32] AWS Machine Learning Blog, "AWS launches frontier agents for security testing and cloud operations" (dated 31 March 2026). https://aws.amazon.com/blogs/machine-learning/aws-launches-frontier-agents-for-security-testing-and-cloud-operations/
- [33] AWS Ops Agent User Guide, "What's new". https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html
- [34] AWS What's New, "AWS Continuum" (June 2026). https://aws.amazon.com/about-aws/whats-new/2026/06/aws-continuum/
- [35] GitHub, `awslabs/mcp`. https://github.com/awslabs/mcp
- [36] AWS What's New, "Agent Toolkit for AWS" (May 2026). https://aws.amazon.com/about-aws/whats-new/2026/05/agent-toolkit/
- [37] AWS DevOps Blog, "Amazon Q Developer end of support announcement". https://aws.amazon.com/blogs/devops/amazon-q-developer-end-of-support-announcement/
- [38] Amazon Q Developer User Guide, "Amazon Q Developer IDE plugins end of support". https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html
- [39] AWS, "AWS Quick". https://aws.amazon.com/quick/
- [40] AWS What's New, "Introducing Amazon Quick Suite: your agentic AI-powered workspace" (October 2025). https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-quick-suite-agentic-ai-powered-workspace
- [41] AWS, "AWS Transform". https://aws.amazon.com/transform/
- [42] AWS Migration and Modernization Blog, "AWS Transform is generally available". https://aws.amazon.com/blogs/migration-and-modernization/aws-transform-generally-available
- [43] AWS What's New, "AWS Transform for mainframe is now generally available" (May 2025). https://aws.amazon.com/about-aws/whats-new/2025/05/aws-transform-mainframe-generally-available
- [44a] AWS What's New, "AWS launches AWS Transform custom" (December 2025). https://aws.amazon.com/about-aws/whats-new/2025/12/transform-custom-organization-wide-modernization
- [44] AWS Marketplace, "AI agents and tools". https://aws.amazon.com/marketplace/solutions/ai-agents-and-tools
- [45] AWS What's New, "Introducing AI agents and tools in AWS Marketplace" (16 July 2025). https://aws.amazon.com/about-aws/whats-new/2025/07/ai-agents-tools-aws-marketplace

Competitors (fetched 18 December 2026)

- [C1] Google, Agent Development Kit. https://adk.dev/
- [C2] GitHub API: licences and releases of `google/adk-*`, `microsoft/agent-framework`, `openai/openai-agents-*`, `anthropics/claude-agent-sdk-*`.
- [C3] Microsoft, "Microsoft Agent Framework version 1.0", 3 April 2026. https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/
- [C4] GitHub, `microsoft/autogen` (archived). https://github.com/microsoft/autogen
- [C5] OpenAI Agents SDK documentation. https://openai.github.io/openai-agents-python/
- [C6] Anthropic, Claude Agent SDK overview. https://code.claude.com/docs/en/agent-sdk/overview
- [C7] Google Cloud Blog, "Introducing Gemini Enterprise Agent Platform", 22 April 2026. https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform
- [C8] Google Cloud, Gemini Enterprise Agent Platform release notes. https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- [C9] Microsoft Learn, Foundry Agent Service overview. https://learn.microsoft.com/en-us/azure/foundry/agents/overview
- [C10] Microsoft Learn, hosted agents. https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents
- [C11] OpenAI, agents guide. https://developers.openai.com/api/docs/guides/agents
- [C12] OpenAI, "Introducing the Agents API", 10 September 2026. https://openai.com/index/introducing-the-agents-api/
- [C13] OpenAI, "Introducing AgentKit" (6 October 2025, updated 3 June 2026). https://openai.com/index/introducing-agentkit/
- [C14] Anthropic, "Claude Managed Agents", 8 April 2026. https://claude.com/blog/claude-managed-agents
- [C15] Anthropic, Managed Agents overview. https://platform.claude.com/docs/en/managed-agents/overview
- [C16] GitHub issue `openai/openai-agents-python#1374` (A2A request; seen in search results only). https://github.com/openai/openai-agents-python/issues/1374
- [C17] Anthropic, Claude in Amazon Bedrock. https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock
- [C18] Anthropic, Claude in Microsoft Foundry. https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry
- [C19] Microsoft, Foundry Agent Service pricing. https://azure.microsoft.com/en-us/pricing/details/foundry-agent-service/
- [C20] Google, Gemini Enterprise Agent Platform price sheet (PDF, undated). https://services.google.com/fh/files/emails/b_502770571_gemini_enterprise_agent_platform_pricing.pdf

OpenSearch

- [O1] Amazon Bedrock User Guide, knowledge base vector store setup. https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-setup.html
- [O2] Amazon Bedrock User Guide, Managed Knowledge Base. https://docs.aws.amazon.com/bedrock/latest/userguide/kb-build-managed.html
- [O3] Amazon OpenSearch Service Developer Guide, S3 vector engine. https://docs.aws.amazon.com/opensearch-service/latest/developerguide/s3-vector-opensearch-integration-engine.html
- [O4] Amazon OpenSearch Service Developer Guide, S3 vector bucket integration. https://docs.aws.amazon.com/opensearch-service/latest/developerguide/s3-opensearch-vector-bucket-integration.html
- [O5] OpenSearch documentation, agentic memory. https://docs.opensearch.org/latest/ml-commons-plugin/agentic-memory/
- [O6] OpenSearch 3.3.0 release notes (and 3.0.0, 3.2.0). https://github.com/opensearch-project/opensearch-build/blob/main/release-notes/opensearch-release-notes-3.3.0.md
- [O7] OpenSearch documentation source, agentic memory with Strands tutorial. https://github.com/opensearch-project/documentation-website/blob/main/_tutorials/gen-ai/agents/agentic-memory-strands.md
- [O8] OpenSearch documentation, agents. https://docs.opensearch.org/latest/ml-commons-plugin/agents-tools/agents/index/
- [O9] OpenSearch documentation, MCP server APIs. https://docs.opensearch.org/latest/ml-commons-plugin/api/mcp-server-apis/index/
- [O10] OpenSearch documentation, agentic search. https://docs.opensearch.org/latest/vector-search/ai-search/agentic-search/index/
- [O11] GitHub, `opensearch-project/ml-commons` issue 3737 (A2A RFC). https://github.com/opensearch-project/ml-commons/issues/3737
- [O12] GitHub, `opensearch-project/opensearch-mcp-server-py`. https://github.com/opensearch-project/opensearch-mcp-server-py
- [O13] Amazon OpenSearch Service Developer Guide, MCP server template. https://docs.aws.amazon.com/opensearch-service/latest/developerguide/cfn-template-mcp-server.html
- [O14] Amazon OpenSearch Service Developer Guide, AWS MCP Server; and What's New, July 2026. https://docs.aws.amazon.com/opensearch-service/latest/developerguide/aws-mcp-server.html and https://aws.amazon.com/about-aws/whats-new/2026/07/amazon-opensearch-service-agent/
- [O15] AWS What's New, agentic search in Amazon OpenSearch Service (November 2025). https://aws.amazon.com/about-aws/whats-new/2025/11/opensearch-service-agentic-search
- [O16] AWS What's New, agentic AI for log analytics and observability (March 2026). https://aws.amazon.com/about-aws/whats-new/2026/03/opensearch-agentic-ai-log-analytics-observability
- [O17] Linux Foundation, "Linux Foundation announces OpenSearch Software Foundation", 16 September 2024. https://linuxfoundation.org/press/linux-foundation-announces-opensearch-software-foundation-to-foster-open-collaboration-in-search-and-analytics

---

## Loose ends

Unverified, conflicting or likely to go stale. None of these is stated as fact in the body.

- **Frontier agents GA date:** the Ops Agent user guide says 30 March 2026, while the AWS blog post is dated 31 March 2026 [32], [33]. The post also uses names introduced later (Continuum, Ops Agent), so it has been edited since publication.
- **Kiro autonomous agent:** no GA announcement found; treat it as preview.
- **Kiro licence:** no explicit statement found. The public repository is an issue tracker. Kiro Crew is Apache-2.0.
- **Shared Kiro Crew and the Quick and Kiro shared licence:** seen on Amazon's news page [2]. The details were not checked against Kiro's own docs.
- **Amazon Q Developer:**
  - A claim that new Q Developer sign-ups were blocked from 15 May 2026 comes from a secondary source only.
  - The announcement date of the end of support was not confirmed.
- **Amazon Q Business:**
  - That AWS Quick is its successor rests on an AWS page seen only in a search summary.
  - A claim that Q Business closed to new customers on 31 July 2026 is from a third-party site only.
  - The exact date and history of the rename from "Amazon Quick Suite" to "AWS Quick" were not found.
- **Statuses taken from link text:** the statuses of AWS Context, Bedrock Gateway and smart routing, and the Continuum previews come from Amazon's news page and the recap [2], [3]. Their own product pages were not opened. AWS Context itself was not checked at all.
- **Claude Managed Agents for Bedrock:**
  - The 14-Region preview figure and the "no additional charge" wording come from search summaries of the AWS and Anthropic posts. The AWS blog post [46] was not read in full.
  - One outlet called it a "beta".
- **Garman keynote:** the "super users" framing is taken from AWS's own recap [3]. Direct quotes reported by the press, such as "the super users of the cloud today" and the remarks about trust, were not checked against a transcript.
- **Adoption figures** ("tens of thousands" of AgentCore customers; third-quarter 2026 deployments) are AWS's own and unaudited [2].
- **Bedrock catalogue size:** the user guide says "hundreds" of models [5]; the recap says "more than 100" [3].
- **AgentCore Policy language:** the name "Dogwood" and its compatibility with Cedar were noted from the AgentCore docs, but the policy language reference was not read.
- **Policy authoring price:** the pricing page's table and its text disagree, per 1,000 tokens versus per million tokens [19].
- **Storage behind managed services:**
  - The AgentCore Memory backing store is undocumented.
  - The store behind the Bedrock Managed Knowledge Base is not named.
- **Memory consolidation and reflection steps:** checked earlier on the built-in strategies page [18a] but not re-read on 18 December.
- **Nova Act Regions:** US East (N. Virginia) only at GA [25]. Later Region expansion not checked.
- **Marketplace size:** "thousands" of listings is AWS's claim [44]. The figure of 900 or more at launch is from press coverage.
- **Transform for VMware GA date:** May 2025, from the What's New listing; the post was not opened.
- **Competitor table:**
  - Google: the date Agent Engine was renamed Agent Runtime (22 April or 14 May 2026) is uncertain.
  - Google: the rates are from an undated PDF price sheet [C20].
  - Microsoft: Foundry hosted agents' GA status is unclear, and no rates are published [C10], [C19].
  - OpenAI: "no native A2A" rests partly on a secondary source [C16].
  - Anthropic: the Claude Agent SDK's licence position conflicts between the Python repository's LICENSE file and the docs [C6].
- **OpenSearch:**
  - Later agentic-memory changes (moved into ML Commons in 3.5, search APIs in 3.6, retention in 3.8) come from search summaries only.
  - The S3 Vectors integration is still marked "preview" in the OpenSearch Service docs, although S3 Vectors itself is GA.
- **Names and Regions change quickly.** Product names (Quick, Ops Agent, Continuum, Agents Classic), Region lists and quotas changed several times in 2026. Recheck any of them before quoting.
