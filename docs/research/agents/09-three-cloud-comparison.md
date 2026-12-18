# AWS, Google and Microsoft agent platforms side by side

## How this was built

Written on 18 December 2026 from the three cloud documents in this set, [06 (AWS)](06-aws-agentic-ai.md), [07 (Google)](07-google-agentic-ai.md) and [08 (Microsoft)](08-microsoft-agentic-ai.md), after the review pass recorded in the [README](README.md).

- **No new claims.** Every fact here comes from one of those three documents. Each row names the section it came from, and the primary sources are cited there.
- **Same checks as the sources.** A fact that is uncertain in its source document is marked uncertain here too. Its loose end stays in that document.
- **Interpretation is labelled.** The strategy section repeats each document's own interpretation, which is labelled as such there. It is not the vendor's statement.
- **The layers are this research set's own.** None of the three vendors publishes this grouping.

## Summary

- **The same five pieces:** all three clouds sell an agent platform made of the same pieces:
  - an open-source SDK;
  - a managed runtime that isolates each session;
  - a tool gateway that speaks MCP;
  - managed memory;
  - an identity for each agent, plus governance on top.
- **Where they differ:**
  - how long a session can run;
  - how compute is billed;
  - how far identity reaches beyond the vendor's own cloud;
  - which assistant or coding product sits on top.
- **Three bets:**
  - **AWS** wants to be the place to run anyone's agent, metered by the second.
  - **Google** owns every layer from chips to a billion-user assistant, and still hedges with other vendors' models.
  - **Microsoft** is betting on the directory: every agent, whoever built it, gets an Entra identity.

  These three readings come from the documents' labelled interpretations.

```mermaid
flowchart TB
    subgraph Top[Assistants, coding agents and ready-made agents]
        A1[AWS: Kiro, AWS Quick, Ops Agent, Continuum, Transform]
        G1[Google: Gemini for business and the Gemini agent, Antigravity, Deep Research]
        M1[Microsoft: Microsoft 365 Copilot, Cowork, GitHub Copilot and Agent HQ]
    end
    subgraph Gov[Identity and governance]
        A2[AgentCore Identity, Policy, Agent Registry, IAM for agents]
        G2[Agent Identity, Agent Registry, Agent Gateway, Model Armor]
        M2[Entra Agent ID, Agent 365, Foundry Control Plane]
    end
    subgraph Run[Managed runtime, tools and memory]
        A3[AgentCore Runtime, Gateway, Memory]
        G3[Agent Runtime, Sessions, Memory Bank]
        M3[Foundry Agent Service, toolboxes, memory]
    end
    subgraph SDK[Open-source SDK]
        A4[Strands Agents, Apache-2.0]
        G4[ADK, Apache-2.0]
        M4[Agent Framework, MIT]
    end
    subgraph Mod[Models]
        A5[Bedrock: Nova, Ergo, Anthropic, OpenAI, open-weight]
        G5[Gemini 4, Model Garden incl. Claude]
        M5[Foundry catalogue: OpenAI, Anthropic, open, MAI]
    end
    Top --> Gov --> Run --> SDK --> Mod
```

## 1. Equivalent pieces

| Piece | AWS | Google | Microsoft |
|---|---|---|---|
| Platform name | Amazon Bedrock and Bedrock AgentCore ([06 §1](06-aws-agentic-ai.md#1-the-offering-in-layers)) | Gemini Enterprise Agent Platform, formerly Vertex AI ([07 §1.1](07-google-agentic-ai.md#11-current-names-and-old-names)) | Microsoft Foundry, formerly Azure AI Foundry ([08 §2.2](08-microsoft-agentic-ai.md#22-microsoft-foundry-and-its-model-catalogue)) |
| Models | Bedrock: Nova, Ergo (open-weight, custom licence), Anthropic, OpenAI, open-weight models ([06 §1](06-aws-agentic-ai.md#1-the-offering-in-layers), [§5.2](06-aws-agentic-ai.md#52-interpretation-not-stated-by-aws)) | Gemini 4 family; Model Garden with 200+ models including Claude and Gemma ([07 §1](07-google-agentic-ai.md#1-the-map-in-layers)) | Foundry catalogue, "more than 11,000 models", including OpenAI, Claude and Microsoft's MAI models ([08 §2.2](08-microsoft-agentic-ai.md#22-microsoft-foundry-and-its-model-catalogue)) |
| Own silicon | Trainium ([06 §5.1](06-aws-agentic-ai.md#51-what-aws-says)) | TPUs, including TPU 8i for agent inference ([07 §4.1](07-google-agentic-ai.md#41-what-google-has-said)) | Not covered in 08 |
| Open-source SDK | Strands Agents: Python, TypeScript, Rust preview; Apache-2.0 ([06 §4](06-aws-agentic-ai.md#4-comparison-with-google-microsoft-openai-and-anthropic)) | ADK: Python, TypeScript, Go, Java, Kotlin; Apache-2.0 ([07 §2.2](07-google-agentic-ai.md#22-layer-2-build-tools-and-protocols)) | Agent Framework: .NET and Python, Go in preview; MIT; replaces Semantic Kernel and AutoGen ([08 §2.3](08-microsoft-agentic-ai.md#23-microsoft-agent-framework)) |
| Low-code builder | Not covered in 06 | Agent Studio ([07 §2.2](07-google-agentic-ai.md#22-layer-2-build-tools-and-protocols)) | Copilot Studio ([08 §2.1](08-microsoft-agentic-ai.md#21-summary-table)) |
| Managed runtime | AgentCore Runtime, GA October 2025 ([06 §3](06-aws-agentic-ai.md#3-inside-agentcore-runtime)) | Agent Runtime, formerly Agent Engine, GA July 2026 ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform)) | Foundry Agent Service, GA 16 March 2026; hosted agents listed as GA by September 2026 ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Vendor-run agent loop | AgentCore harness; Claude Managed Agents and OpenAI's harness on Bedrock (preview) ([06 §1](06-aws-agentic-ai.md#1-the-offering-in-layers)) | Managed Agents API, "powered by the Antigravity harness" (preview) ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform)) | Prompt agents, optionally run by the Microsoft Copilot harness (preview) ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Tools behind one MCP endpoint | AgentCore Gateway: OpenAPI, Smithy, Lambda, API Gateway and MCP servers combined into one virtual MCP server ([06 §3.5](06-aws-agentic-ai.md#35-gateway-apis-and-lambda-as-mcp-tools)) | 50+ Google-managed MCP servers; MCP Toolbox for Databases ([07 §2.2](07-google-agentic-ai.md#22-layer-2-build-tools-and-protocols)) | Toolboxes: one managed MCP endpoint per agent's tool set ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Code execution and browser | AgentCore Code Interpreter and Browser; Nova Act ([06 §1](06-aws-agentic-ai.md#1-the-offering-in-layers)) | Code Execution / Agent Sandbox; Computer Use tool ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform), [§1](07-google-agentic-ai.md#1-the-map-in-layers)) | Code interpreter as a built-in tool ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Memory | AgentCore Memory: short-term events, long-term records extracted by strategies ([06 §3.7](06-aws-agentic-ai.md#37-memory-strategies)) | Sessions and Memory Bank ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Conversation state, optionally in your own Cosmos DB; memory as a built-in tool ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Agent identity | AgentCore Identity: workload identity, token vault, OAuth 2LO and 3LO, on-behalf-of exchange; IAM for agents in preview ([06 §3.6](06-aws-agentic-ai.md#36-identity-inbound-and-outbound-auth-delegated-access)) | Agent Identity: a SPIFFE-format ID, a native IAM type ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform)) | Entra Agent ID, with blueprints and third-party agents ([08 §2.6](08-microsoft-agentic-ai.md#26-agent-365-and-entra-agent-id)) |
| Registry and policy | Agent Registry; AgentCore Policy on every Gateway tool call; Greenlight (preview) ([06 §5.1](06-aws-agentic-ai.md#51-what-aws-says), [§3.5](06-aws-agentic-ai.md#35-gateway-apis-and-lambda-as-mcp-tools)) | Agent Registry; Agent Gateway with Model Armor ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform)) | Agent 365 registry and control plane, $15 per user per month ([08 §2.6](08-microsoft-agentic-ai.md#26-agent-365-and-entra-agent-id)) |
| Evaluation | AgentCore Evaluations; accepts OpenTelemetry and OpenInference spans from agents outside AWS ([06 §3.8](06-aws-agentic-ai.md#38-observability-on-opentelemetry)) | Agent Evaluation, simulated users and environments ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Evaluation in Foundry; agent optimizer (preview) ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Observability | OpenTelemetry-compatible, into CloudWatch ([06 §3.8](06-aws-agentic-ai.md#38-observability-on-opentelemetry)) | OpenTelemetry with the GenAI conventions, into Cloud Trace, Logging and Monitoring ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | OpenTelemetry into Application Insights ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| A2A | A Runtime protocol; Registry lists A2A endpoints ([06 §4](06-aws-agentic-ai.md#4-comparison-with-google-microsoft-openai-and-anthropic)) | Google created A2A and gave it to the Linux Foundation; v1.0 in March 2026 ([07 §2.2](07-google-agentic-ai.md#22-layer-2-build-tools-and-protocols)) | A2A v1.0 GA in Foundry Agent Service ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Coding agents | Kiro (IDE, CLI, autonomous agent); Q Developer IDE plugins end 30 April 2027 ([06 §2.5](06-aws-agentic-ai.md#25-kiro-and-the-end-of-amazon-q-developer-in-the-ide)) | Antigravity; Gemini CLI for enterprise; Jules winds down 31 December 2026 ([07 §2.4](07-google-agentic-ai.md#24-layer-4-ready-made-agents)) | GitHub Copilot cloud agent, CLI and app; Agent HQ hosts Claude and Codex ([08 §2.1](08-microsoft-agentic-ai.md#21-summary-table)) |
| Assistant for staff | AWS Quick ([06 §2.7](06-aws-agentic-ai.md#27-aws-quick-formerly-amazon-quick-suite-successor-to-amazon-q-business)) | Gemini for business and the Gemini agent ([07 §2.5](07-google-agentic-ai.md#25-layer-5-assistants-for-people)) | Microsoft 365 Copilot, Researcher, Analyst and Cowork ([08 §2.1](08-microsoft-agentic-ai.md#21-summary-table)) |

## 2. The runtimes in numbers

| | AgentCore Runtime (AWS) | Agent Runtime (Google) | Foundry hosted agents (Microsoft) |
|---|---|---|---|
| What you deploy | A container image, or code uploaded directly, answering on HTTP, MCP, A2A or AG-UI ([06 §3.4](06-aws-agentic-ai.md#34-framework-and-model-agnosticism)) | Six routes: four source-based ones are Python only; a Dockerfile or prebuilt image works for any language, listening on port 8080 ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | A container or a .zip, written with any framework ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Isolation | One microVM per session; memory sanitised at teardown ([06 §3.1](06-aws-agentic-ai.md#31-the-unit-of-isolation-is-the-session)) | Not described per session in 07; instances scale between `min_instances` and `max_instances` ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Each session in a VM-isolated sandbox ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Longest run | 8 hours on microVMs; up to 14 days on EC2 "Instances" ([06 §3.2](06-aws-agentic-ai.md#32-session-lifetime-and-limits)) | "Up to 7 days", Google's claim ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform)) | Not stated in 08 |
| Size | 0.25 vCPU and 1 GB up to 8 vCPU and 32 GB; default 2 vCPU and 8 GB ([06 §3.3](06-aws-agentic-ai.md#33-compute-shape-and-platform-v2)) | 1 to 8 CPU, 1 to 32 Gi; default 4 CPU and 4 Gi ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Not stated in 08 |
| Cold start | Platform V2 starts each session from a snapshot ([06 §3.3](06-aws-agentic-ai.md#33-compute-shape-and-platform-v2)) | "Sub-second cold starts", Google's claim ([07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform)) | Not stated in 08 |
| Compute price | Per second of active use; no CPU charge in I/O wait; Arm V2 $0.1276 per vCPU-hour, $0.0169 per GB-hour ([06 §3.3](06-aws-agentic-ai.md#33-compute-shape-and-platform-v2)) | $0.085 per vCPU-hour, $0.009 per GiB-hour from June 2026, from an undated Google price sheet ([06 §4](06-aws-agentic-ai.md#4-comparison-with-google-microsoft-openai-and-anthropic), a loose end there) | vCPU-hour and GiB-hour on allocated resources; no rates published ([06 §4](06-aws-agentic-ai.md#4-comparison-with-google-microsoft-openai-and-anthropic)) |

The prices are not comparable as they stand. AWS bills active CPU and does not bill time spent waiting on I/O. That matters for an agent, which spends much of its life waiting for a model to respond ([06 §3.3](06-aws-agentic-ai.md#33-compute-shape-and-platform-v2)). Whether Google's rate is billed the same way is not covered in this set.

## 3. Memory

All three split memory the same way:

- **Short-term:** the events of a session, written turn by turn.
- **Long-term:** facts that a model extracts from those events.

| | AWS AgentCore Memory | Google Memory Bank | Microsoft Foundry |
|---|---|---|---|
| Short-term | Raw events, one per turn; expire after 7 to 365 days ([06 §3.7](06-aws-agentic-ai.md#37-memory-strategies)) | Sessions: events plus conversation state ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Conversation state in the Agent Runtime, optionally in your own Cosmos DB ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Long-term | Records extracted by strategies: semantic, user preference, summary, episodic. With no strategy, nothing is extracted ([06 §3.7](06-aws-agentic-ai.md#37-memory-strategies)) | An LLM extracts facts, then consolidates them with existing memories; optional TTL ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Long-term memory entered preview at Build 2026; now a built-in tool ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |
| Your control over extraction | Built-in, built-in with your prompts and model, or fully self-managed ([06 §3.7](06-aws-agentic-ai.md#37-memory-strategies)) | Steered with topics and few-shot examples ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Not covered in 08 |
| Backing store | Not documented ([06 §3.7](06-aws-agentic-ai.md#37-memory-strategies)) | Not stated in 07 | Cosmos DB for state when you bring your own ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |

Both AWS and Google run consolidation when memory is written, not when it is read. A search specialist may find this the most interesting difference from an index: a memory record can be rewritten or merged after it lands, which an append-only inverted index never does ([07 §5](07-google-agentic-ai.md#5-for-someone-specialising-in-search)).

## 4. Identity and governance

All three give an agent an identity of its own, rather than letting it borrow a user's or a service's. They differ in how far that identity reaches.

- **AWS:**
  - Each agent has a workload identity.
  - Outbound credentials live in a token vault and are added outside the agent's code, so "the agent never holds them".
  - Policy intercepts every tool call that passes through Gateway.
  - Sources: [06 §3.6](06-aws-agentic-ai.md#36-identity-inbound-and-outbound-auth-delegated-access) and [§3.5](06-aws-agentic-ai.md#35-gateway-apis-and-lambda-as-mcp-tools).
- **Google:**
  - Each agent has a SPIFFE-format ID that is a native IAM type, bound to the runtime.
  - Agent Gateway is the policy enforcement point, with Model Armor in line against prompt injection.
  - Source: [07 §2.3](07-google-agentic-ai.md#23-layer-3-runtime-and-governance-gemini-enterprise-agent-platform).
- **Microsoft:**
  - Each agent has an Entra identity, created from a blueprint.
  - Agents from other vendors can join, and Amazon Bedrock and n8n are named. So can local agents such as GitHub Copilot CLI and Claude Code (preview).
  - Agent 365 is the registry and control plane over all of them.
  - Source: [08 §2.6](08-microsoft-agentic-ai.md#26-agent-365-and-entra-agent-id).

In this research set, Microsoft is the only one of the three whose identity product is documented as covering agents running on another vendor's platform.

## 5. Search and retrieval for agents

This is where the three meet the weekend plan.

| | AWS | Google | Microsoft |
|---|---|---|---|
| Managed retrieval | Bedrock Knowledge Bases; OpenSearch Serverless and managed clusters are supported vector stores. The newer Managed Knowledge Base does not name its store ([06 §6.1](06-aws-agentic-ai.md#61-vector-store-for-bedrock-knowledge-bases)) | Agent Search (formerly Vertex AI Search), with separate ranking, grounded generation and check-grounding APIs ([07 §5](07-google-agentic-ai.md#5-for-someone-specialising-in-search)) | Agentic retrieval in Azure AI Search (Foundry IQ): plan subqueries, run keyword, vector or hybrid in parallel, rerank, merge ([08 §5.1](08-microsoft-agentic-ai.md#51-agentic-retrieval-in-azure-ai-search-foundry-iq)) |
| Web grounding | Not covered in 06 | Grounding with Google Search: the model writes the queries; billed per query, $14 per 1,000 after 5,000 free a month ([07 §5](07-google-agentic-ai.md#5-for-someone-specialising-in-search)) | Grounding with Bing Search, powered by Web IQ; data "flows outside the Azure compliance boundary" ([08 §5.2](08-microsoft-agentic-ai.md#52-web-grounding-bing-and-web-iq)) |
| Billing unit | Not covered in 06 | Per query the model runs, counting uncited ones ([07 §5](07-google-agentic-ai.md#5-for-someone-specialising-in-search)) | Per token: one question with three subqueries reranking 50 chunks of 500 tokens each is 75,000 reranking tokens ([08 §5.1](08-microsoft-agentic-ai.md#51-agentic-retrieval-in-azure-ai-search-foundry-iq)) |
| Retrieval as an MCP tool | OpenSearch MCP server, deployable on AgentCore Runtime ([06 §6.4](06-aws-agentic-ai.md#64-the-opensearch-mcp-server-and-amazon-opensearch-service)) | MCP Toolbox for Databases lists Elasticsearch, not OpenSearch ([07 §2.2](07-google-agentic-ai.md#22-layer-2-build-tools-and-protocols)) | Knowledge bases expose an MCP endpoint ([08 §5.1](08-microsoft-agentic-ai.md#51-agentic-retrieval-in-azure-ai-search-foundry-iq)) |
| Open engine | OpenSearch, governed by the OpenSearch Software Foundation; agentic search GA in 3.3 ([06 §6.3](06-aws-agentic-ai.md#63-opensearchs-own-agent-features-ml-commons), [§6.5](06-aws-agentic-ai.md#65-governance)) | None named | Azure AI Search's engine is not public; do not assume it is Lucene ([08 §5.3](08-microsoft-agentic-ai.md#53-why-this-matters-to-a-lucene-or-opensearch-specialist)) |

Documents 07 and 08 draw the same conclusion in their labelled interpretations:

- Retrieval has become a tool that an agent calls many times per task.
- The agent writes the queries itself.
- So cost per call, fan-out and rerank depth matter as much as ranking quality.

Of the three, only AWS's stack builds on an open-source engine that you can study and contribute to.

## 6. For a Java reader

| | AWS | Google | Microsoft |
|---|---|---|---|
| Agent SDK in Java | Not listed: Strands is Python, TypeScript and Rust preview ([06 §4](06-aws-agentic-ai.md#4-comparison-with-google-microsoft-openai-and-anthropic)) | ADK Java 2.0 and ADK Kotlin 2.x, with graph workflows ([07 §2.2](07-google-agentic-ai.md#22-layer-2-build-tools-and-protocols)) | Agent Framework has no Java; the Foundry agents SDK has `azure-ai-agents` for Java ([08 §2.2](08-microsoft-agentic-ai.md#22-microsoft-foundry-and-its-model-catalogue)) |
| Running Java on the managed runtime | Any container ([06 §3.4](06-aws-agentic-ai.md#34-framework-and-model-agnosticism)) | Any container on port 8080; the source-based routes are Python only ([07 §3.1](07-google-agentic-ai.md#31-how-the-pieces-fit-at-run-time)) | Any container or .zip ([08 §3.1](08-microsoft-agentic-ai.md#31-foundry-agent-service)) |

## 7. Strategy, as each document reads it

These are the labelled interpretations from each source document, placed side by side. They are not the vendors' statements.

| | AWS ([06 §5.2](06-aws-agentic-ai.md#52-interpretation-not-stated-by-aws)) | Google ([07 §4.3](07-google-agentic-ai.md#43-interpretation-mine-not-googles)) | Microsoft ([08 §4.4](08-microsoft-agentic-ai.md#44-interpretation)) |
|---|---|---|---|
| Where the money is | Runtime, inference and governance, metered whatever the framework | Managed runtime, memory, governance and evaluation; protocols and SDKs given away | Runtime, identity, governance and data layers; SDKs given away |
| What they are betting on | Being the place to run anyone's agent | Owning every layer, designed together | Owning the directory every agent must sign in to |
| Hedge on models | Hosts Anthropic and OpenAI harnesses; Ergo open weights | Claude in Model Garden and inside the Gemini agent | Non-exclusive OpenAI licence, Anthropic models, own MAI models |
| Product churn in 2026 | Bedrock Agents to "Classic"; Q Developer to Kiro; DevOps Agent to Ops Agent; Security Agent to Continuum | Vertex AI to Agent Platform; Agentspace to Gemini Enterprise to Gemini for business; Gemini CLI to Antigravity; Jules ends | Azure AI Foundry to Microsoft Foundry; Semantic Kernel and AutoGen to Agent Framework; coding agent renamed cloud agent |

Read together, the three have converged on giving away the SDK and the protocols and charging for the runtime and governance. The interpretations differ mainly over which layer each vendor treats as its point of control. This last observation is this document's, drawn from the three interpretations above.

## Loose ends

This document adds no claims of its own, so its loose ends are the ones it inherits. The ones that matter most for a comparison:

- **Google's runtime price** comes from an undated price sheet ([06, Loose ends](06-aws-agentic-ai.md#loose-ends)).
- **The Agent Engine to Agent Runtime rename date** (22 April or 14 May 2026) is unsettled ([06, Loose ends](06-aws-agentic-ai.md#loose-ends)).
- **Microsoft hosted agents' GA:** 08 has no exact GA day, and 06 says the docs do not state a GA status. 08's September recap lists them as GA ([08, Loose ends](08-microsoft-agentic-ai.md#loose-ends)).
- **Entra Agent ID** has no dated GA announcement ([08, Loose ends](08-microsoft-agentic-ai.md#loose-ends)).
- **Status of Google platform parts:** the docs give no status for Sessions, Registry, Gateway, Evaluation or Observability ([07, Loose ends](07-google-agentic-ai.md#loose-ends)).
- **Memory backing stores:** AWS does not document which store backs AgentCore Memory. 07 does not say what backs Memory Bank.
- **Gaps:** no figure in this set compares session limits, cold starts or price for the same workload across the three. A fair comparison would need the same agent deployed on each, which this set has not done.
