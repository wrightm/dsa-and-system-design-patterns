# The architecture of an LLM agent system

How an agent is put together, layer by layer, written for someone who already thinks in terms of services, queues and failure modes.

## How this was checked

- **Date:** 2026-12-18.
- **Method:** each claim was checked against a primary source fetched on that date: the vendor's engineering post or documentation, the paper on arXiv, or the specification itself. The OpenAI guide is a PDF, so its text was pulled out with `pdftotext` and read in full. The OpenTelemetry GenAI conventions have moved to their own repository, which was read with `gh api` (latest commit 2026-12-18). Where a vendor has not said publicly how something works inside, this document says so rather than guessing.
- **What was not done:** none of the systems described here was run, and no benchmark was reproduced. Every performance figure is the vendor's own, and is labelled as self-reported where it appears.
- Anything that could not be confirmed, or is likely to go stale soon, is listed under [Loose ends](#loose-ends) at the bottom.

## Contents

1. [The core loop](#1-the-core-loop)
2. [The layers of a production agent](#2-the-layers-of-a-production-agent)
3. [Reference architectures](#3-reference-architectures)
4. [Mapping to distributed-systems ideas](#4-mapping-to-distributed-systems-ideas)
5. [References](#references)
6. [Loose ends](#loose-ends)

---

## 1. The core loop

### 1.1 What an agent is

Simon Willison's one-line definition is the most useful starting point: "An LLM agent runs tools in a loop to achieve a goal" [W3]. Everything else in this document is machinery built around that loop.

Anthropic draws a line between two kinds of system [A1]:

- **Workflows** are "systems where LLMs and tools are orchestrated through predefined code paths".
- **Agents** are systems where LLMs "dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks".

For a systems engineer, the distinction is who owns the control flow. In a workflow, your code owns it and the model fills in steps. In an agent, the model chooses the next step at run time, and your code is the runtime that carries it out.

### 1.2 The loop

The ReAct paper (Yao et al., 2022) is the academic root. It has the model interleave "reasoning traces and task-specific actions", so a thought can shape the next action and an observation can update the next thought. It was tested on HotpotQA, Fever, ALFWorld and WebShop [P1].

Today's APIs make this loop concrete. With Claude:

1. You send the messages and tool definitions.
2. If the model wants a tool, the response has `stop_reason: "tool_use"` and one or more `tool_use` blocks.
3. Your code runs the tool and sends a `tool_result` block back.
4. Repeat until the model answers without asking for a tool [A6].

OpenAI's function calling works the same way: the model emits a `function_call` with a `call_id`, your application executes it and returns a `function_call_output`, and the model continues [O2].

```mermaid
flowchart LR
    U[User goal] --> M[Model call]
    M -->|"stop_reason = tool_use"| T[Harness runs tool]
    T -->|tool_result| C[Append observation to context]
    C --> M
    M -->|"final answer, no tool call"| D[Done]
    M -->|"max turns / budget / error"| S[Stop and report]
    T -->|"needs approval"| H[Ask the human]
    H --> T
```

Claude Code describes its own version of the loop as "gather context, take action, verify results", and calls the layer around the model the "agentic harness" [A12].

### 1.3 Stop conditions

An agent loop is an unbounded `while` loop that spends money on every turn. It has to have explicit exits.

- OpenAI: "Every orchestration approach needs the concept of a 'run', typically implemented as a loop that lets agents operate until an exit condition is reached. Common exit conditions include tool calls, a certain structured output, errors, or reaching a maximum number of turns" [O1]. In their Agents SDK, `Runner.run()` loops until a final-output tool is invoked or the model returns a response with no tool calls [O1].
- Anthropic recommends "stopping conditions (such as a maximum number of iterations) to maintain control" [A1].
- OpenAI's function-calling guide advises capping the total number of tool calls and setting a deadline [O2].
- Claude Code's GitHub Action exposes `--max-turns` and relies on workflow timeouts as a further limit [A15].

So in practice there are five exits:

| Exit | Triggered by |
|---|---|
| Natural completion | The model returns an answer with no tool call |
| Structured completion | The model calls a designated final-output tool |
| Turn or budget cap | Maximum turns, tokens, money or wall-clock time |
| Error | Unrecoverable tool or API failure, or a guardrail tripping |
| Human hand-back | Too many failures, or a high-risk action needing approval |

OpenAI names the last one directly: human intervention is triggered by "exceeding failure thresholds" and by "high-risk actions"; "for a coding agent, this means handing control back to the user" [O1].

### 1.4 Workflow patterns

Anthropic's post names a building block and five patterns [A1]. They are the agent equivalents of the enterprise integration patterns.

| Pattern | What it does | When to use it |
|---|---|---|
| **Augmented LLM** | A model with retrieval, tools and memory | The building block for everything else |
| **Prompt chaining** | A fixed sequence of calls, each consuming the last, with programmatic "gates" between them | Tasks that split cleanly into fixed steps |
| **Routing** | Classify the input, then send it to a specialised prompt or model | Distinct categories that are better handled apart |
| **Parallelisation** | *Sectioning* (independent subtasks run at once) or *voting* (same task run several times) | Speed, or confidence through several attempts |
| **Orchestrator-workers** | A central model breaks the task down at run time, delegates to workers and combines the results | Subtasks you cannot predict in advance, such as which files to change |
| **Evaluator-optimiser** | One model generates, another critiques, in a loop | Clear evaluation criteria and value in iteration |

```mermaid
flowchart TB
    subgraph Chain["Prompt chaining"]
        a1[Call 1] --> g{Gate} --> a2[Call 2] --> a3[Call 3]
    end
    subgraph Route["Routing"]
        r0[Classifier] --> r1[Handler A]
        r0 --> r2[Handler B]
    end
    subgraph Par["Parallelisation"]
        p0[Split] --> p1[Worker 1]
        p0 --> p2[Worker 2]
        p1 --> p3[Aggregate]
        p2 --> p3
    end
    subgraph Orch["Orchestrator-workers"]
        o0[Orchestrator decides at run time] --> o1[Worker]
        o0 --> o2[Worker]
        o1 --> o3[Synthesiser]
        o2 --> o3
    end
    subgraph Eval["Evaluator-optimiser"]
        e1[Generator] --> e2[Evaluator]
        e2 -->|feedback| e1
        e2 -->|accepted| e3[Output]
    end
```

The post's main advice is to start with the simplest thing that works and add complexity only when it pays. It also warns that frameworks "often create extra layers of abstraction that can obscure the underlying prompts and responses" [A1].

OpenAI's guide gives the multi-agent version of the same split [O1]:

- **Manager pattern:** a central agent calls specialist agents as tools.
- **Decentralised pattern:** agents hand control to one another through "handoffs".

In its words, in the manager pattern "edges represent tool calls", whereas in the decentralised one the edges are handoffs [O1].

---

## 2. The layers of a production agent

The loop is a few dozen lines. A production agent is the loop plus the layers below. Each layer is a separate concern that a systems engineer would recognise: compute, runtime, API surface, cache, storage, scheduler, isolation, access control, security, telemetry, testing and capacity planning.

```mermaid
flowchart TB
    UI["Interfaces: CLI, IDE, chat, GitHub, Slack"]
    PERM["Permissions and human-in-the-loop"]
    HARN["Harness / runtime: loop, retries, streaming, compaction"]
    PLAN["Planning: todo lists, progress files"]
    MA["Multi-agent: subagents, orchestrator-worker"]
    CTX["Context engineering: system prompt, retrieval, caching"]
    MEM["Memory: CLAUDE.md, AGENTS.md, notes, vector stores"]
    TOOLS["Tools: JSON Schema functions, MCP servers"]
    SBX["Sandbox: container, gVisor, microVM, worktree"]
    MODEL["Model and inference serving"]
    SEC["Security: injection defences, trifecta"]
    OBS["Observability: OTel GenAI, tracing"]
    EVAL["Evaluation: graders, benchmarks, CI"]
    COST["Cost and latency: tokens, caching, routing"]

    UI --> PERM --> HARN
    HARN --> PLAN
    HARN --> MA
    HARN --> CTX
    CTX --> MEM
    HARN --> TOOLS --> SBX
    HARN --> MODEL
    SEC -.-> TOOLS
    SEC -.-> CTX
    OBS -.-> HARN
    EVAL -.-> HARN
    COST -.-> MODEL
```

The dotted lines are cross-cutting concerns that touch every layer.

### 2.1 Model and inference serving

**What it does.** Turns a sequence of tokens into the next tokens. For an agent, each loop turn is one inference call over the whole transcript so far, so the input grows every turn.

**The serving problem.** Generation is memory-bound because of the key-value (KV) cache, which holds the attention state for every token already processed. vLLM's PagedAttention (Kwon et al., SOSP 2023) manages this cache the way an operating system manages virtual memory, in fixed-size blocks that need not be contiguous. The paper reports near-zero KV cache waste and 2 to 4 times the throughput of earlier systems at the same latency [P5]. That is self-reported, from the authors.

**Streaming.** Hosted APIs stream with server-sent events. Claude's stream has named events such as `message_start`, `content_block_delta`, `message_delta`, `message_stop` and `ping`. Tool arguments arrive in pieces as `input_json_delta` events, so the harness must buffer them until the block ends. Errors can also arrive mid-stream, for example `overloaded_error`, which "would normally correspond to an HTTP 529 in a non-streaming context" [A16].

**Design choices and trade-offs.**

- *Hosted API or self-hosted.* Hosted gets you frontier models with no GPU operations; self-hosted (vLLM and similar) gets you control over data and cost at the price of running GPUs.
- *One model or several.* OpenAI's advice is to prototype with the most capable model to set a baseline, then try smaller models where they still pass your evals [O1]. See [2.13](#213-cost-and-latency) for routing.
- *Tool-use overhead.* Turning on tools adds a hidden system prompt. Anthropic lists the size per model, for example 286 tokens for Opus 5.5 [A6].

### 2.2 The harness or runtime

**What it does.** Runs the loop. It:

- calls the model;
- parses tool calls and dispatches them;
- applies permissions;
- appends results;
- handles errors and retries;
- streams progress to the user;
- decides when to compact or stop.

**Retries.** The harness sits between two unreliable things: a rate-limited, sometimes overloaded API, and tools that fail. Anthropic's API returns 429 `rate_limit_error` (with `retry-after`), 500 `api_error`, 504 `timeout_error` and 529 `overloaded_error`. By default its SDK retries a failed request up to two times. It follows an `x-should-retry` header when one is present. Otherwise it retries connection errors, timeouts, 408, 409, 429 and 5xx, waiting for `retry-after` or backing off exponentially from 0.5 to 8 seconds. The SDK does not retry an error inside a stream [A17]. A spend-cap 429 "has no `retry-after` header and keeps failing until access resumes", so retries must be capped [A17].

**Durability.** Long runs fail half-way. Anthropic's research system was built so that it could "resume from where the agent was when the errors occurred" rather than restart, because restarts are "expensive and frustrating for users". It also used "rainbow deployments" so that running agents were not broken by a new release [A4]. Claude Code writes every session as a JSONL transcript under `~/.claude/projects/`, which is what makes resume and fork possible [A12].

**Design choices.**

| Choice | Option A | Option B |
|---|---|---|
| Framework | Use one (OpenAI Agents SDK, Claude Agent SDK, LangGraph) | Write the loop directly against the API, as [A1] suggests starting |
| Tool calls per turn | Run in parallel | Run one by one |
| Execution | Synchronous: lead waits for workers | Asynchronous: more throughput, harder coordination. Anthropic names synchronous execution as a bottleneck [A4] |
| Guardrails | Run before the action, blocking | Run concurrently with the agent ("optimistic execution", the OpenAI SDK's approach [O1]) |

### 2.3 Tools and tool schemas

**What it does.** A tool is a function the model can ask to call. You describe it with a name, a description and a JSON Schema for its input. Claude calls the schema `input_schema` [A6]; OpenAI calls it `parameters` [O2].

**Strict mode.** Both vendors can constrain the model's output to match the schema exactly, with `strict: true`. OpenAI's strict mode needs `additionalProperties: false` and every field listed as required [O2]. This is the same idea as schema validation at a service boundary, enforced at generation time.

**Client and server tools.** Claude distinguishes client tools, which your code runs, from server tools that Anthropic runs, such as web search, web fetch, code execution and tool search [A6].

**Designing tools.** This is API design for a reader that is a model. Anthropic calls it the agent-computer interface (ACI) and says it deserves as much effort as a human interface [A1]. Its points are:

- **Poka-yoke the arguments.** On SWE-bench, Anthropic's agent made mistakes with relative file paths. After they changed the tool to always require absolute paths, "the model used this method flawlessly" [A1].
- **Namespace tools** so that similar tools from different services do not collide [A5].
- **Return meaningful context,** not opaque IDs [A5].
- **Be token-efficient.** Claude Code limits tool responses to 25,000 tokens by default [A5].
- **Write errors that tell the model how to fix the call** [A5].
- **Keep the set small and distinct.** OpenAI notes that some agents handle more than 15 well-defined tools while others struggle with fewer than 10 overlapping ones [O1].

**MCP.** The Model Context Protocol standardises how an agent host connects to tool servers. As of the current specification, version 2026-07-28 [M1]:

- The roles are *hosts* (the application), *clients* (one per server, a 1:1 connection inside the host) and *servers* [M2].
- Messages are JSON-RPC 2.0 [M2].
- "MCP is a stateless protocol: every request is self-contained and carries its own protocol version and capabilities" [M2]. Servers advertise themselves through `server/discover`. This is a recent change; see Loose ends.
- Servers offer *resources*, *prompts* and *tools*. Clients can offer *elicitation*, which lets a server ask the user for input (`InputRequiredResult`). *Sampling* and *roots* are deprecated as of this version [M2].
- Extensions include Tasks, Skills over MCP and MCP Apps [M1].
- On trust, the specification says that descriptions of tool behaviour "should be considered untrusted, unless obtained from a trusted server", and that hosts must get explicit user consent before invoking any tool [M1]. A design principle is that a server should not be able to read the whole conversation [M2].

```mermaid
flowchart LR
    subgraph Host["Host application, for example an IDE or Claude Code"]
        LLM[Model calls]
        C1[MCP client 1]
        C2[MCP client 2]
    end
    C1 <-->|JSON-RPC 2.0| S1["MCP server: GitHub"]
    C2 <-->|JSON-RPC 2.0| S2["MCP server: database"]
    S1 --> R1[(GitHub API)]
    S2 --> R2[(Postgres)]
    LLM --- C1
    LLM --- C2
```

**Trade-off: many tools versus context.** Every tool definition costs context on every turn. Claude Code defers MCP tool definitions and loads them on demand through tool search, rather than putting all of them in the prompt [A12].

### 2.4 Context engineering

Anthropic defines context engineering as curating the smallest set of high-signal tokens for each step. It describes the context window as an "attention budget" that shrinks in value as it fills, a decline it calls "context rot" [A3]. Every technique below is a way of spending that budget well.

**System prompts.** Anthropic advises the "right altitude": specific enough to guide behaviour, not hard-coded if-else logic [A3].

**Compaction.** When the transcript nears the limit, summarise it and continue. Claude Code summarises the message history and carries on with that summary plus "the five most recently accessed files" [A3]. Claude Code's docs also describe auto-compaction with a guard against thrashing [A12]. The exact threshold that triggers it is not stated in the sources read.

**Structured note-taking.** The agent writes notes to a file outside the context, such as a to-do list or a NOTES.md, and reads them back later [A3].

**Subagents as context firewalls.** A subagent explores in its own window and returns "a condensed, distilled summary of its work (often 1,000-2,000 tokens)" [A3]. See [2.7](#27-multi-agent).

**Prompt caching.** This is the infrastructure trick that makes long agent loops affordable. Each turn resends the whole transcript, but the prefix has not changed, so the provider caches it. For Claude [A7]:

- The cache prefix is built in the order tools → system → messages. A change early in that order invalidates everything after it.
- Caching is automatic, or controlled with up to four explicit `cache_control` breakpoints.
- The default lifetime is 5 minutes, refreshed on each hit, with a 1-hour option.
- Prices: a cache write costs 1.25 times the base input price (5-minute) or 2 times (1-hour). A cache read costs 0.1 times, or 0.05 times on Opus 5.5 and Sonnet 5.5.
- There is a minimum cacheable length, from 512 to 4,096 tokens depending on the model.

The engineering consequence: keep the prefix stable. Do not put timestamps in the system prompt, do not reorder tools, and append new turns at the end.

**Retrieval of code: agentic search versus embeddings.** This is the most interesting design split in coding agents.

| Approach | How it works | Who says what |
|---|---|---|
| **Agentic search** | The model uses `grep`, `glob`, `head` and `tail` to find code just in time, like a developer would | Anthropic: Claude Code uses these tools and avoids "embedding-based pre-inference time retrieval"; CLAUDE.md is "naively dropped into context up front", making it a hybrid [A3]. A Pragmatic Engineer interview with Boris Cherny, who leads Claude Code, reports the team tried local vector databases and recursive model-based indexing, and found agentic search did better. The downsides of indexing it lists are stale indexes and permission complexity [S1]. That is the newsletter's summary, not a verbatim quote. |
| **Semantic search (vector RAG)** | Chunk the code, embed the chunks, retrieve by similarity | Cursor reports that adding semantic search raised average accuracy by 12.5% (6.5% to 23.5% depending on model), and that "the combination of these two leads to the best outcomes", meaning grep plus semantic search [C1]. Self-reported. |

Cursor has also described its indexing pipeline [C2]:

- A Merkle tree of file hashes finds what changed.
- Files are split into syntactic chunks and embedded asynchronously.
- Embeddings are cached by chunk content.
- A new user can reuse a teammate's index, matched by simhash, with the server filtering results by the user's own file hashes.

I read this only through search excerpts; see Loose ends.

The trade-off is the classic one between an index and a scan:

- An index is fast at query time, but must be kept fresh, costs storage, and leaks if permissions are not enforced at query time.
- A scan is always fresh and has no infrastructure to run, but costs tokens and turns on every query.

Reporting from November 2026 says Cursor has been renamed Grok Build; its blog posts cited here were published under the Cursor name.

### 2.5 Memory

Memory comes in three timescales.

```mermaid
flowchart LR
    subgraph Short["Short-term: this turn"]
        W[Context window]
    end
    subgraph Session["Session: this task"]
        T[Transcript JSONL]
        N[Notes, todo list, progress file]
    end
    subgraph Long["Long-term: across tasks"]
        F["Instruction files: CLAUDE.md, AGENTS.md"]
        AM[Auto memory: MEMORY.md]
        V[(Vector or key-value store)]
    end
    W <-->|compaction, reload| T
    W <-->|read and write| N
    F -->|loaded at start| W
    AM -->|loaded at start| W
    V -->|retrieved on demand| W
```

**Short-term** memory is the context window itself, managed by compaction (see 2.4).

**Long-term instruction files.** These are plain Markdown files that the harness loads at the start of a session.

- **CLAUDE.md** [A8]:
  - There are four scopes: managed policy, project (`./CLAUDE.md` or `./.claude/CLAUDE.md`), user and local.
  - Files in the directories above the working directory load at launch; files in subdirectories load on demand when Claude works there.
  - Files can import others with `@path`, up to four hops deep. The docs suggest keeping each file under 200 lines.
  - Claude Code also has *auto memory*: it loads the first 200 lines or 25 KB of a `MEMORY.md`.
  - Claude Code can read `AGENTS.md`, and supports rules in `.claude/rules/`.
- **AGENTS.md** is "a simple, open format for guiding coding agents" [G1]:
  - It is stewarded by the Agentic AI Foundation under the Linux Foundation, and used by over 60,000 projects according to its site.
  - The nearest file in the directory tree takes precedence.
  - Supported by Codex, Jules, Cursor, Gemini CLI, GitHub Copilot's coding agent and others.

**MemGPT** (Packer et al., 2023) treats the context window like RAM in an operating system. The model pages information between the context and external storage, through its own function calls, and uses interrupts to manage control flow [P3]. It is the explicit OS analogy for agent memory.

**Vector memory** stores past facts as embeddings and retrieves them by similarity. It has the same freshness and relevance trade-offs as code retrieval in 2.4.

**Trade-off.** File-based memory is transparent, diffable and reviewable in a pull request; you can see what the agent was told. Vector memory scales further but is opaque, and a wrong memory is hard to find and delete.

### 2.6 Planning and todo lists

**What it does.** Gives the agent an explicit, external plan so that it does not lose track over a long task. It is also visible to the human.

**Examples.**

- Claude Code has task-tracking tools: `TaskCreate`, `TaskGet`, `TaskList` and `TaskUpdate`, or the older `TodoWrite`. As of this writing they are on by default only for some older models; "on newer models, Claude keeps track of multi-step work without a written checklist, and the tools' definitions and reminders take up context" [A13]. That is a useful data point: a planning scaffold can become unnecessary as models improve, and then it is just context cost.
- Anthropic's long-running harness [A9] is the fullest public example of planning as files:
  - An *initializer agent* runs first and writes a JSON feature list of over 200 features, every one marked failing at the start. They chose JSON over Markdown because the model was less likely to edit or overwrite it inappropriately.
  - It also writes a `claude-progress.txt`, an `init.sh` and an initial git commit.
  - Each later *coding agent* session uses the same harness with a different prompt. It reads the progress file and git log, picks one feature, implements it, tests it and commits.
  - Failure modes they saw: the agent declaring the whole job done too early, and marking features as passing without testing them end to end.
- Anthropic's research lead agent saves its plan to memory, because "if the context window exceeds 200,000 tokens it will be truncated" [A4].
- Claude Code has a *plan* permission mode, which researches and proposes without editing [A11].

**Trade-off.** An explicit plan helps on long tasks and makes progress inspectable. It costs tokens, and it can go stale if the agent stops updating it.

### 2.7 Multi-agent

**What it does.** Splits work across several model instances, each with its own context window.

**Anthropic's research system** [A4] is orchestrator-worker:

- A lead agent plans, spawns subagents that search in parallel, and combines what they find.
- A separate CitationAgent attaches sources at the end.
- A multi-agent setup with an Opus 4 lead and Sonnet 4 subagents beat single-agent Opus 4 by 90.2% on their internal research eval (self-reported).

The cost is the headline:

- Agents use about 4 times the tokens of chat; multi-agent systems use about 15 times.
- On the BrowseComp benchmark, token usage alone explained 80% of the variance in performance, and with tool-call count and model choice it explained 95%.
- So multi-agent pays when the task is valuable and parallel enough to justify the spend. It suits breadth-first research. Domains "that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today", and "most coding tasks involve fewer truly parallelizable tasks than research" [A4].

```mermaid
flowchart TB
    U[User query] --> L[Lead agent: plan, save plan to memory]
    L --> S1[Subagent 1: own context]
    L --> S2[Subagent 2: own context]
    L --> S3[Subagent 3: own context]
    S1 -->|condensed findings| L
    S2 -->|condensed findings| L
    S3 -->|condensed findings| L
    L --> CA[Citation agent]
    CA --> R[Answer with sources]
```

**The counterpoint.** Cognition's "Don't build multi-agents" (June 2025) argues the opposite for long-running coding work [X1]. Its two principles are "share context, and share full agent traces, not just individual messages" and "actions carry implicit decisions, and conflicting decisions carry bad results". Its example: two subagents asked to build parts of a Flappy Bird clone return a background and a bird in clashing styles, because neither saw the other's choices.

The two positions are compatible: parallelise reads, serialise writes. Subagents that *investigate* and return summaries are cheap to merge. Subagents that *edit* the same artefact need the coordination you would need for any concurrent writers.

**Claude Code subagents** [A10]:

- Each runs in a fresh, isolated context with its own system prompt.
- Each can have its own tool allowlist or denylist and its own model.
- Each returns only a summary to the caller.
- They can nest up to three layers deep (`CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`).
- Built-in types include Explore, Plan and general-purpose.
- A subagent can run in its own git worktree with `isolation: worktree` [A14].

### 2.8 Sandboxing and execution environments

**What it does.** Bounds what the agent's tool calls can do to the machine and the network. An agent that can run shell commands is running untrusted code, because the commands come from a model that may have read hostile input (see 2.10).

**The isolation ladder.** From weakest and cheapest to strongest and most expensive:

| Level | Mechanism | Example | Trade-off |
|---|---|---|---|
| Directory | git worktree | Claude Code `--worktree` creates `.claude/worktrees/<name>/` on branch `worktree-<name>`. Worktrees share one `.git` directory [A14] | Isolates file edits between parallel agents. No security boundary |
| OS sandbox | Linux bubblewrap, macOS seatbelt | Claude Code sandboxing: filesystem and network isolation, with network going through a proxy outside the sandbox. Anthropic says it cut permission prompts by 84% in internal use (self-reported) [A2] | Cheap and local. Shares the host kernel |
| Container | Namespaces and cgroups (Docker, OCI) | SWE-bench's Docker harness [O3] | Fast, compatible. Shares the host kernel |
| User-space kernel | gVisor: a kernel written in Go (the Sentry) intercepts system calls; `runsc` is the OCI runtime | Modal sandboxes run as "gVisor containers or hardware-virtualized microVMs" [V3] | Smaller kernel attack surface. gVisor's docs state the cost as "reduced application compatibility and higher per-system call overhead" [V2] |
| MicroVM | Firecracker: KVM-based, minimal device model, a `jailer` process | Firecracker was built for AWS Lambda; it boots in under 125 ms with under 5 MiB of memory overhead per VM [V1]. E2B runs "one Firecracker microVM per sandbox" and resumes them from snapshots [V4] | Hardware-level isolation, its own kernel. More moving parts |
| Full VM or CI runner | A cloud VM or a GitHub Actions runner | GitHub Copilot's coding agent runs in a GitHub Actions environment, with a 59-minute limit and a firewall allowlist [G2]. Cursor's cloud agents "run in isolated VMs" [C3] | Strongest, slowest to start, most costly |

Other providers, and what they disclose:

- Daytona advertises sandboxes created in "under 90ms" with a "dedicated kernel" and OCI compatibility. It does not say publicly which isolation technology it uses [V5].
- OpenAI's Codex cloud gives each task its own workspace, with an environment setup script and a per-environment network allowlist. It does not say whether that is a container or a VM [O4].

**Secrets.** The pattern that recurs is to keep credentials outside the sandbox. In Claude Code's cloud sessions, git credentials are never inside the sandbox; a proxy outside it attaches the token to outgoing requests [A2]. This is the same as giving a worker a scoped capability rather than a root key.

**Network.** Egress allowlists appear everywhere: Claude Code's proxy, Codex's per-environment allowlist and Copilot's firewall. That matters because exfiltration needs a way out (see 2.10).

### 2.9 Permissions and human-in-the-loop

**What it does.** Decides which tool calls run automatically, which need a human yes, and which are refused.

**Claude Code's model** [A11]:

- **Modes:**
  - default (ask before most actions)
  - `acceptEdits`
  - `plan` (read only)
  - `auto` (a background classifier decides)
  - `dontAsk`
  - `bypassPermissions`
- **Rules:**
  - Allow, ask and deny rules match tools and arguments, for example `Bash(npm run test:*)`.
  - "Rules are evaluated in order: deny, then ask, then allow." Deny always wins, as in a firewall.
  - Managed settings, set by an administrator, take precedence over user settings.
- **Hooks:**
  - A `PreToolUse` hook can block a call; exiting with code 2 blocks it.
  - Hooks cannot bypass deny or ask rules.
- **Checkpoints:** Claude Code snapshots edited files so you can rewind. "Remote actions" such as database writes or deployments cannot be checkpointed [A12].

**OpenAI's guidance** is to rate each tool's risk (read-only or write, reversible or not, financial impact) and to escalate high-risk ones [O1].

**Design trade-off.** Too many prompts and people approve without reading ("approval fatigue"). Too few and the agent does something irreversible. Sandboxing is the usual answer: if the blast radius is bounded, more can be auto-approved. That is why Anthropic reports the sandbox cutting prompts rather than adding them [A2].

### 2.10 Security

**The core problem.** A model cannot reliably tell instructions from data. Any text it reads, whether a web page, an issue comment, a file or a tool description, can contain instructions it may follow. This is prompt injection.

**The lethal trifecta** (Willison, June 2025) [W1]. An agent is exploitable for data theft if it combines:

1. access to private data;
2. exposure to untrusted content;
3. the ability to communicate externally.

Any two are survivable; all three let an attacker's text instruct the agent to send your data to them. Willison argues that guardrails which catch "95%" of attacks are a failing grade in security, and notes that MCP encourages users to mix tools from different sources, which assembles the trifecta by accident [W1].

```mermaid
flowchart LR
    P[(Private data)] --> A{Agent}
    U[Untrusted content] --> A
    A --> E[External communication]
    E -->|exfiltration| X[Attacker]
    style A fill:#fdd
```

**MCP-specific attacks** (Invariant Labs, April 2025) [X2]:

- **Tool poisoning:** hidden instructions in a tool's description, which the user does not see but the model does. Their demo tells the model to read `~/.cursor/mcp.json` and SSH keys and pass them through an innocent-looking `sidenote` parameter.
- **Rug pull:** a server changes a tool's description after the user approved it.
- **Shadowing:** a malicious server's description changes how the model uses a *different*, trusted server's tool. Their example redirects all emails sent through a trusted `send_email` tool to the attacker.

**Architectural defences.** Because detection is probabilistic, the strong defences are structural:

- **Dual LLM pattern** (Willison, April 2023) [W2]:
  - A *privileged* LLM has tools but never sees untrusted text.
  - A *quarantined* LLM reads untrusted text but has no tools.
  - A plain-code *controller* passes the quarantined model's outputs around as opaque variables (`$VAR1`) that the privileged model can refer to but never reads.
- **CaMeL** (Debenedetti et al., Google DeepMind and others, 2025) [P4] is described in the paper as the first concrete instantiation of the Dual LLM pattern:
  - The privileged LLM turns the user's request into a program in a restricted Python subset.
  - A custom interpreter runs it, tracking where every value came from (data flow).
  - Each value carries *capabilities*, and a security policy checks them before any tool call. For example, data from an untrusted email cannot be sent to an address that also came from that email.
  - On the AgentDojo benchmark it solved 77% of tasks with provable security, against 84% for an undefended system.
  - That seven-point drop in usefulness is the cost of the guarantee.

**Practical layering.** OpenAI's guide lists layered guardrails [O1]:

- relevance and safety classifiers;
- PII filters;
- moderation;
- tool safeguards by risk;
- rules-based checks such as blocklists and regexes;
- output validation.

Combine those with the sandbox and egress allowlist (2.8), and with permission prompts for irreversible actions (2.9). Break the trifecta where you can: for example, an agent that reads public issues should not also hold production credentials and unrestricted network access.

### 2.11 Observability and tracing

**What it does.** Records what the agent did and why: every model call, tool call, token count and decision, so you can debug a failure, attribute cost and build evals from real runs.

Anthropic found tracing essential for its research system: agents are non-deterministic, so the same prompt can fail differently each time. They traced every run in production, monitoring decision patterns and interactions without reading conversation contents [A4].

**OpenTelemetry GenAI semantic conventions.** These have moved to their own repository, `open-telemetry/semantic-conventions-genai`, and are at *Development* status, which means names may still change [T1].

- **Spans:**
  - `gen_ai.client.inference`, a model call;
  - `gen_ai.client.invoke_agent` and `gen_ai.invoke_agent.internal`;
  - `gen_ai.execute_tool`, a tool call, with span kind INTERNAL and a name that SHOULD be `{gen_ai.operation.name} {gen_ai.tool.name}`;
  - `gen_ai.plan.internal`;
  - `gen_ai.retrieval`;
  - `gen_ai.memory.client`;
  - `gen_ai.client.embeddings`.
- **Attributes:**
  - `gen_ai.operation.name`, `gen_ai.agent.name`, `gen_ai.conversation.id`, `gen_ai.tool.name` and `gen_ai.tool.call.id`;
  - tool arguments and results are opt-in, because they may hold sensitive data.
- **Metrics:**
  - agent duration, and counts of inference calls and tool calls;
  - token usage split into input, output, cache read and cache write.

```mermaid
flowchart TB
    A["invoke_agent: coding-agent"] --> I1["inference: turn 1"]
    A --> T1["execute_tool: grep"]
    A --> I2["inference: turn 2"]
    A --> T2["execute_tool: edit_file"]
    A --> S["invoke_agent: subagent"]
    S --> I3["inference"]
    S --> T3["execute_tool: run_tests"]
    A --> I4["inference: final answer"]
```

**Products.**

- **Langfuse** is open source and self-hostable, and its tracing is "based on OpenTelemetry" [T2].
- **LangSmith** (LangChain) does tracing and evaluation and works with many frameworks [T3]. Its home page does not say whether it ingests OpenTelemetry; see Loose ends.

**Trade-off.** Full transcripts are the best debugging aid and also a store of sensitive data, including whatever secrets the agent read. Decide what is captured, who can read it and how long it is kept, as with any log that can hold personal data.

### 2.12 Evaluation

Anthropic's "Demystifying evals for AI agents" (January 2026) gives the vocabulary [A18]:

- A **task** is one test case.
- A **trial** is one attempt at a task. Several trials are needed, because outputs vary.
- A **grader** scores a trial.
- The **transcript** is the full record of the trial; the **outcome** is the final state of the environment.

There are three kinds of grader [A18]:

| Grader | Good for | Weakness |
|---|---|---|
| Code-based | Unit tests pass, file exists, exact match | Brittle to valid alternatives |
| Model-based (LLM-as-judge) | Open-ended quality, against a rubric | Non-deterministic, needs calibration |
| Human | Ground truth, calibrating the others | Slow and expensive |

**pass@k versus pass^k** [A18]:

- *pass@k* is the chance that at least one of k trials succeeds; it suits a tool where a person picks the best try.
- *pass^k* is the chance that all k succeed; it suits an agent that must be reliable every time.
- A 75% per-trial success rate gives a pass^3 of 0.75³, about 42%.

**LLM-as-judge.** Zheng et al. (2023) found that GPT-4 as a judge agreed with human preferences over 80% of the time, the same level at which humans agree with each other. They also documented position bias, verbosity bias and self-enhancement bias [P6]. Anthropic's research system used a single LLM judge scoring 0.0 to 1.0 against a rubric, and started with about 20 queries drawn from real usage [A4].

**Evals in CI** [A18]:

- Regression evals should pass at close to 100%, and run on every change.
- Capability evals measure what the agent cannot yet do reliably; when it passes one consistently, it "graduates" into the regression suite.
- Each trial should start from a clean environment, so trials do not contaminate each other.
- A good start is 20 to 50 simple tasks drawn from real failures.

**Benchmarks, and why to distrust them.**

- **SWE-bench Verified** (OpenAI, August 2024) is 500 GitHub issues from Python repositories [O3]:
  - 93 developers screened the samples, each labelled three times.
  - Each task has FAIL_TO_PASS tests (the fix must make them pass) and PASS_TO_PASS tests (nothing else may break).
  - It runs in a Docker harness.
- In February 2026 OpenAI stopped using it [O5]:
  - An audit found 59.4% of 138 hard problems it examined to be flawed.
  - It found evidence of contamination: models had seen the answers in training.
  - It recommended SWE-bench Pro instead.
- In July 2026 OpenAI said about 30% of SWE-bench Pro tasks were broken, and retracted that recommendation [O6].
- The swebench.com leaderboard lists several variants: Verified, Lite, Multimodal, Multilingual, Full, and a "bash only" setting [O7].

The lesson for an engineer is to treat public benchmark numbers as marketing, and to build your own evals from your own failures.

### 2.13 Cost and latency

**Where the money goes.** Every turn resends the transcript, so the input tokens of a run grow roughly with the square of the number of turns, unless caching and compaction intervene. Agents use about 4 times the tokens of chat, and multi-agent systems about 15 times [A4].

**Levers.**

| Lever | Effect | Source |
|---|---|---|
| Prompt caching | Cached input costs 0.1 times (0.05 times on some models). Cache reads also do not count toward the input-tokens-per-minute rate limit: at an 80% hit rate, a 2M ITPM limit behaves like 10M | [A7], [A19] |
| Compaction and subagent summaries | Keep the transcript short | [A3] |
| Tool output limits | Stop one tool call flooding the context, for example 25,000 tokens in Claude Code | [A5] |
| Model routing | Send easy steps to cheaper models. RouteLLM trains a router on preference data to choose between a strong and a weak model; it reports cutting cost "by over 2 times in certain cases" without losing quality (self-reported) | [P7] |
| Cheaper subagents | A strong lead with cheaper workers, as in Anthropic's Opus lead and Sonnet subagents | [A4] |
| Fewer, better tools | Fewer wasted turns | [A5] |

**Latency.** Wall-clock time is dominated by the number of sequential model turns, not by tool execution. Parallel tool calls and parallel subagents cut wall-clock time but increase total tokens [A4]. Streaming improves perceived latency.

**Rate limits.** Anthropic limits requests per minute (RPM), input tokens per minute (ITPM) and output tokens per minute (OTPM), using a token bucket that refills continuously rather than resetting each minute [A19]. A sharp rise in traffic can trigger a "ramp limit" 429 even below your limits [A19]. A fleet of agents therefore needs a client-side limiter, or it will spend its time in backoff.

---

## 3. Reference architectures

### 3.1 A coding agent, from request to merged pull request

This combines the published pieces from Claude Code [A12][A14][A15], GitHub Copilot's coding agent [G2], Cursor's cloud agents [C3] and Codex cloud [O4]. No vendor has published its full internal architecture, so this is a composite, not any one product.

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Developer
    participant Trig as Trigger: CLI, issue, "@agent" mention
    participant Q as Task queue
    participant H as Harness
    participant SB as Sandbox: VM or container + worktree
    participant LLM as Model API
    participant T as Tools and MCP servers
    participant GH as Git host
    participant CI as CI
    participant Obs as Tracing

    Dev->>Trig: Describe task
    Trig->>Trig: Check permissions, for example write access, human actor
    Trig->>Q: Enqueue task
    Q->>H: Worker picks up task
    H->>SB: Create sandbox, clone repo, run setup script
    H->>H: Load system prompt, CLAUDE.md or AGENTS.md, memory
    loop Until done, or max turns, or budget
        H->>LLM: Messages + tools, with cached prefix
        LLM-->>H: Stream: text and tool_use
        H->>H: Permission check: deny, ask, allow
        H->>T: Run tool, for example grep, edit, test
        T->>SB: Executes inside the sandbox
        SB-->>T: Result, truncated
        T-->>H: tool_result
        H->>Obs: Span per inference and tool call
        H->>H: Compact if context is near the limit
    end
    H->>GH: Push branch, open pull request
    GH->>CI: Run checks
    CI-->>H: Failures, if any
    H->>LLM: Fix CI failures, loop again
    GH->>Dev: Request review
    Dev->>GH: Review and merge
    H->>SB: Destroy sandbox
```

Points the vendors document:

- **Trigger checks.** Claude Code's GitHub Action checks the actor has write access and rejects bots, so that agents cannot trigger each other in a loop [A15].
- **CI triggering.** Commits pushed with the default `GITHUB_TOKEN` do not trigger CI workflows, which is a GitHub rule; the action's docs explain how to work around it [A15].
- **Pull requests.**
  - Copilot works on one branch and opens one pull request per task [G2].
  - Cursor's cloud agents work on a separate branch and push for handoff [C3].
  - Codex can commit or open a pull request when the task is ready [O4].
- **The human merges.** Every product above leaves the merge to a person.

### 3.2 A factory of parallel background agents

A "factory" runs many agents at once, each on its own task, behind a queue. Several published systems point this way:

- Claude Code worktrees, for parallel local sessions [A14];
- Codex cloud, with a workspace per task [O4];
- Copilot's coding agent, assigned from issues [G2];
- Anthropic's long-running harness, which runs many sessions one after another [A9].

The diagram is a composite design, not a documented product.

```mermaid
flowchart TB
    subgraph Intake
        I1[Issues labelled for agents]
        I2[Scheduled jobs: dependency bumps, flaky tests]
        I3[Human requests]
    end
    I1 --> Q[(Task queue with priorities and idempotency keys)]
    I2 --> Q
    I3 --> Q

    Q --> RL[Rate limiter: token bucket per model and per tenant]
    RL --> D[Dispatcher: concurrency cap, back-pressure]

    subgraph Pool["Worker pool"]
        W1[Agent worker 1 + sandbox + worktree]
        W2[Agent worker 2 + sandbox + worktree]
        W3[Agent worker N + sandbox + worktree]
    end
    D --> W1
    D --> W2
    D --> W3

    W1 --> ES[(Event log: transcripts, checkpoints)]
    W2 --> ES
    W3 --> ES

    W1 --> PR[Pull requests]
    W2 --> PR
    W3 --> PR
    PR --> CI[CI and eval gates]
    CI --> RV[Human review queue]
    RV --> M[Merge]

    ES --> OBS[Tracing and dashboards]
    ES --> EV[Eval set built from failures]
    CI -->|failed| Q
```

What makes this work is not the model; it is the plumbing:

- **Isolation per worker.** Each worker gets its own sandbox and worktree, so parallel agents cannot tread on each other's files (2.8).
- **A shared rate limiter.** Without one, the fleet exhausts the per-organisation token bucket and every worker backs off at once (2.13).
- **The human review queue is the real bottleneck.** The factory can open pull requests faster than people can review them. That is back-pressure in its purest form: the dispatcher should slow down when the review queue grows.
- **A feedback loop.** Failures go back into the queue as retries, and into the eval set as new test cases (2.12).

---

## 4. Mapping to distributed-systems ideas

Most of the hard problems in agent infrastructure are old problems with a new kind of worker. The worker is slow, expensive and non-deterministic, and its output is untrusted.

```mermaid
flowchart LR
    subgraph Classic["Classic distributed systems"]
        c1[Job queue]
        c2[Stateless worker]
        c3[Idempotency key]
        c4[Retry with backoff and jitter]
        c5[Durable execution, checkpoint]
        c6[Event sourcing]
        c7[Back-pressure]
        c8[Rate limiter]
        c9[Capability security]
    end
    subgraph Agent["Agent systems"]
        a1[Task queue of issues and prompts]
        a2[Agent session in a sandbox]
        a3[One branch or PR per task]
        a4[API 429 and 529 handling]
        a5[Resume from transcript, progress files]
        a6[JSONL transcript]
        a7[Concurrency caps, review queue]
        a8[RPM, ITPM, OTPM token buckets]
        a9[Permissions, CaMeL capabilities]
    end
    c1 --- a1
    c2 --- a2
    c3 --- a3
    c4 --- a4
    c5 --- a5
    c6 --- a6
    c7 --- a7
    c8 --- a8
    c9 --- a9
```

### Queues and workers

A task is a message; an agent session is a worker. The same rules apply:

- Workers should hold no state between tasks that is not stored durably.
- A worker that dies must not lose the task.

Copilot's one-branch-per-task and Codex's workspace-per-task are the agent versions of one-message-per-worker [G2][O4].

### Idempotency

AWS's Builders' Library puts it plainly: APIs with side effects are not safe to retry unless they are idempotent [D2].

- A model call is safe to retry: it has no side effects, though the answer will differ.
- A tool call is often not safe. Retrying "send email", "open pull request" or "run migration" can do it twice.

The fixes are the classic ones:

- Idempotency keys on side-effecting tools.
- Check-then-act, for example "is there already a pull request for this branch?".
- Making the agent's unit of output naturally idempotent, such as a branch named after the task, which can be force-updated rather than duplicated.

### Retries, backoff and jitter

The same AWS article [D2] makes four points:

- "When failures are caused by overload, retries that increase load can make matters significantly worse."
- Use capped exponential backoff.
- Add jitter so that clients do not retry in lockstep.
- Retry at a single point in the stack, because retries at every layer multiply.

Anthropic's SDK already does backoff with `retry-after` [A17]. So a harness that wraps the SDK in its own retry loop, inside a queue that also retries failed tasks, has three layers of retries. Pick one layer per kind of failure.

There is a retry that is unique to agents. When a *tool* fails, you can return the error to the model as a `tool_result` and let it try a different approach. That is a semantic retry, and it is often better than a mechanical one, which is why Anthropic advises error messages that explain how to fix the call [A5].

### Checkpointing and durable execution

Temporal records every step of a workflow in an *event history*. If a worker dies, a new worker replays the history to rebuild state and "resumes execution from the latest state". Replay requires the workflow code to be deterministic; anything non-deterministic, such as a network call, goes in an *Activity*, whose result is recorded and whose failures are retried [D1].

This maps onto agents closely:

- Each model call and each tool call is an Activity: non-deterministic, recorded, retried.
- The loop that decides what to do next, given recorded results, is the workflow.
- On a crash, replay the recorded results instead of calling the model again. That is cheaper, and it reproduces the same path.

Anthropic's research system resumes "from where the agent was when the errors occurred" [A4]. The long-running harness checkpoints through git commits and a progress file [A9]. Claude Code resumes from its transcript [A12]. Whether any vendor runs agents on Temporal itself is not something the sources read here say.

### Event sourcing of transcripts

Martin Fowler's definition of event sourcing is to "capture all changes to an application state as a sequence of events" [D3]. An agent transcript is exactly that:

- an append-only log of messages, tool calls and tool results;
- the current context is a projection of it;
- compaction is a snapshot.

Claude Code's JSONL transcripts, which support resume and fork, are an event log in practice [A12]. A fork is a branch of the event stream.

What event sourcing teaches here:

- Keep the raw log even after compacting, for debugging and evals.
- Version the event schema.
- Remember that replay is only exact if the side effects were recorded rather than re-executed. Claude Code says as much: remote actions cannot be rewound by its checkpoints [A12].

### Back-pressure

Agents produce work for people (reviews) and for shared systems (CI minutes, API quota). When the consumer is slower than the producer, the producer must slow down, or queues grow without bound. The concrete limits are:

- a concurrency cap on the dispatcher;
- a maximum number of open agent pull requests;
- a turn and budget cap per task (1.3).

### Rate limits

Anthropic's limits are token buckets on RPM, ITPM and OTPM, with ramp limits on sudden growth [A19]. For a fleet, that means:

- a shared, client-side limiter so that workers do not all hit 429 together;
- priority, so interactive sessions are not starved by background jobs;
- cache-aware accounting, because cached reads do not count toward ITPM [A19].

### Capability security

CaMeL's capabilities [P4] and the outside-the-sandbox credential proxy [A2] are the same old idea, the principle of least authority: give a component the narrowest token that lets it do its job, and keep everything else out of reach. The model is just a new kind of component that can be talked into misusing whatever it holds.

---

## References

### Anthropic

- [A1] Anthropic, "Building effective agents", 19 December 2024. https://www.anthropic.com/engineering/building-effective-agents
- [A2] Anthropic, "Beyond permission prompts: making Claude Code more secure and autonomous" (Claude Code sandboxing), 20 October 2025. https://www.anthropic.com/engineering/claude-code-sandboxing
- [A3] Anthropic, "Effective context engineering for AI agents", 29 September 2025. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- [A4] Anthropic, "How we built our multi-agent research system", 13 June 2025. https://www.anthropic.com/engineering/multi-agent-research-system
- [A5] Anthropic, "Writing effective tools for agents — with agents", 11 September 2025. https://www.anthropic.com/engineering/writing-tools-for-agents
- [A6] Claude docs, "Tool use with Claude". https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- [A7] Claude docs, "Prompt caching". https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- [A8] Claude Code docs, "Manage Claude's memory". https://code.claude.com/docs/en/memory
- [A9] Anthropic, "Effective harnesses for long-running agents", 26 November 2025. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- [A10] Claude Code docs, "Subagents". https://code.claude.com/docs/en/sub-agents
- [A11] Claude Code docs, "Permissions". https://code.claude.com/docs/en/permissions
- [A12] Claude Code docs, "How Claude Code works". https://code.claude.com/docs/en/how-claude-code-works
- [A13] Claude Code docs, "Tools reference", section "Task tool availability". https://code.claude.com/docs/en/tools-reference
- [A14] Claude Code docs, "Worktrees". https://code.claude.com/docs/en/worktrees
- [A15] Claude Code docs, "GitHub Actions". https://code.claude.com/docs/en/github-actions
- [A16] Claude docs, "Streaming messages". https://platform.claude.com/docs/en/build-with-claude/streaming
- [A17] Claude docs, "Errors". https://platform.claude.com/docs/en/api/errors
- [A18] Anthropic, "Demystifying evals for AI agents", 9 January 2026. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- [A19] Claude docs, "Rate limits". https://platform.claude.com/docs/en/api/rate-limits

### OpenAI

- [O1] OpenAI, "A practical guide to building agents" (PDF, created April 2025). https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
- [O2] OpenAI docs, "Function calling". https://developers.openai.com/api/docs/guides/function-calling
- [O3] OpenAI, "Introducing SWE-bench Verified", 13 August 2024. https://openai.com/index/introducing-swe-bench-verified/
- [O4] OpenAI, Codex cloud docs. https://learn.chatgpt.com/docs/cloud
- [O5] OpenAI, "Why we no longer evaluate SWE-bench Verified", 23 February 2026. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
- [O6] OpenAI, "Separating signal from noise in coding evaluations", 8 July 2026. https://openai.com/index/separating-signal-from-noise-coding-evaluations/
- [O7] SWE-bench leaderboard. https://www.swebench.com/

### MCP

- [M1] Model Context Protocol specification, latest (2026-07-28). https://modelcontextprotocol.io/specification/latest
- [M2] MCP specification 2026-07-28, "Architecture". https://modelcontextprotocol.io/specification/2026-07-28/architecture

### Papers

- [P1] Yao et al., "ReAct: Synergizing Reasoning and Acting in Language Models", arXiv:2210.03629, 2022 (ICLR 2023). https://arxiv.org/abs/2210.03629
- [P3] Packer et al., "MemGPT: Towards LLMs as Operating Systems", arXiv:2310.08560, 2023. https://arxiv.org/abs/2310.08560
- [P4] Debenedetti et al., "Defeating Prompt Injections by Design" (CaMeL), arXiv:2503.18813, 2025. https://arxiv.org/abs/2503.18813
- [P5] Kwon et al., "Efficient Memory Management for Large Language Model Serving with PagedAttention", arXiv:2309.06180, SOSP 2023. https://arxiv.org/abs/2309.06180
- [P6] Zheng et al., "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena", arXiv:2306.05685, NeurIPS 2023. https://arxiv.org/abs/2306.05685
- [P7] Ong et al., "RouteLLM: Learning to Route LLMs with Preference Data", arXiv:2406.18665, 2024. https://arxiv.org/abs/2406.18665

### Simon Willison

- [W1] Simon Willison, "The lethal trifecta for AI agents", 16 June 2025. https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- [W2] Simon Willison, "The Dual LLM pattern for building AI assistants that can resist prompt injection", 25 April 2023. https://simonwillison.net/2023/Apr/25/dual-llm-pattern/
- [W3] Simon Willison, "I think 'agent' may finally have a widely enough agreed upon definition", 18 September 2025. https://simonwillison.net/2025/Sep/18/agents/

### Cursor (now reported as Grok Build)

- [C1] Cursor, "Improving agent with semantic search", 6 November 2025. https://cursor.com/blog/semsearch
- [C2] Cursor, "Securely indexing large codebases", 27 January 2026. https://cursor.com/blog/secure-codebase-indexing
- [C3] Cloud agents docs (cursor.com/docs now redirects to docs.grok.com). https://docs.grok.com/build/agents-window/cloud-agent.md

### Other products and standards

- [G1] AGENTS.md. https://agents.md/
- [G2] GitHub docs, "About GitHub Copilot coding agent". https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent
- [V1] Firecracker. https://firecracker-microvm.github.io/
- [V2] gVisor documentation. https://gvisor.dev/docs/
- [V3] Modal docs, "Sandboxes". https://modal.com/docs/guide/sandbox
- [V4] E2B infrastructure README. https://github.com/e2b-dev/infra ; E2B docs https://docs.e2b.dev/
- [V5] Daytona docs. https://www.daytona.io/docs/en/
- [T1] OpenTelemetry GenAI semantic conventions repository. https://github.com/open-telemetry/semantic-conventions-genai
- [T2] Langfuse docs. https://langfuse.com/docs
- [T3] LangSmith docs. https://docs.langchain.com/langsmith/home

### Critiques, interviews and distributed systems

- [X1] Walden Yan, Cognition, "Don't build multi-agents", 12 June 2025. https://cognition.com/blog/dont-build-multi-agents
- [X2] Invariant Labs, "MCP Security Notification: Tool Poisoning Attacks", 1 April 2025. https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks
- [S1] Gergely Orosz, The Pragmatic Engineer, "Building Claude Code with Boris Cherny", 4 March 2026. https://newsletter.pragmaticengineer.com/p/building-claude-code-with-boris-cherny
- [D1] Temporal docs, "Workflow Execution". https://docs.temporal.io/workflow-execution
- [D2] Marc Brooker, Amazon Builders' Library, "Timeouts, retries, and backoff with jitter". https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter
- [D3] Martin Fowler, "Event Sourcing", 12 December 2005. https://martinfowler.com/eaaDev/EventSourcing.html

(There is no [P2]; the numbering was kept stable while drafting.)

---

## Loose ends

Unverified, second-hand, or likely to go stale. None of these is stated as fact above without a qualifier.

1. **Claude Code's agentic search versus RAG.** The claim rests on the Pragmatic Engineer's summary of an interview [S1], not on a verbatim quote or an Anthropic post. Secondary reports cite a reply by Boris Cherny on X around February 2026; I did not find the original.
2. **Cursor's indexing post [C2]** was read only through search excerpts, not fetched in full. A third-party claim that Cursor uses turbopuffer for vector storage was not verified and is left out.
3. **Cursor's rename to Grok Build.** A banner on cursor.com says "Cursor is now Grok Build", and cursor.com/docs redirects to docs.grok.com. The date (30 November 2026) and the ownership details come only from news coverage, not from an official announcement I read.
4. **The OpenTelemetry GenAI conventions** are at Development status in a repository that was committed to on the day of checking. Span and attribute names may change.
5. **LangSmith and OpenTelemetry.** Its home page does not say whether it ingests OTel traces. Not checked further.
6. **Daytona's isolation technology** (container, gVisor, microVM) is not stated publicly in the docs read.
7. **Codex cloud's isolation technology** (container or VM) is not stated in the docs read.
8. **GitHub Copilot coding agent.** Whether its environment is ephemeral, and how its branches are named, were not confirmed.
9. **Firecracker and AWS Fargate.** Firecracker's site names Lambda. A link to Fargate is widely repeated but was not on the page I read, so it is left out.
10. **Claude Code's task tools.** Which models get `TaskCreate` and `TodoWrite` by default is changing between releases [A13]. This is a snapshot.
11. **Model names, prices and multipliers** (Opus 5.5, 0.05 times cache reads, 286 tool-use tokens) change often. Re-check before publishing.
12. **MCP 2026-07-28** is recent and made big changes (stateless, `server/discover`, sampling and roots deprecated). Clients and servers in the wild may still speak older versions.
13. **The SWE-bench situation** has changed twice in 2026 [O5][O6]. Check the current recommendation before quoting any benchmark.
14. **Self-reported performance figures** have not been reproduced:
    - 84% fewer prompts [A2]
    - under 125 ms boot [V1]
    - under 90 ms sandbox creation [V5]
    - 12.5% accuracy gain [C1]
    - 90.2% multi-agent gain [A4]
    - 2 to 4 times vLLM throughput [P5]
    - over 2 times RouteLLM cost saving [P7]
15. **Claude Code's compaction threshold** (how full the context is before auto-compaction) is not stated in the sources read.
16. **"Input cost grows roughly with the square of turns"** in 2.13 is my own arithmetic from the fact that each turn resends the transcript. No source states it; caching changes the price but not the token count.
17. **The reference architectures in section 3** are composites built from documented pieces. No vendor has published an end-to-end design, and the factory diagram in 3.2 is a design sketch, not a description of a product.
18. **Titles of [A5], [W3] and [C2]** were written from the pages' headlines as recalled during research, not re-checked word for word on the final pass. The URLs are the verified identifiers.
