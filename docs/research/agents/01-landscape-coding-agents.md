# The landscape of AI coding agents, December 2026

## How this was checked

Checked on 18 December 2026. Each product entry was checked against its vendor's own documentation, blog or changelog, fetched that day where the site allowed it. Each open source entry was checked against its GitHub repository through the GitHub API: licence (SPDX identifier, or the licence file where GitHub reports `NOASSERTION`), whether the repository is archived, and the date of the last push. Star counts are a snapshot from that API call and will drift. Acquisitions and shutdowns were checked against the acquirer's or vendor's announcement where one exists, and otherwise against named press reports, which are marked as such. Benchmarks were checked against the papers and the benchmark maintainers' pages. Search-engine summaries and SEO comparison sites were used only to find primary sources, never as the source for a claim. Anything that could not be confirmed this way is in "Loose ends" at the bottom, not in the body.

## Summary: how the field divides up

The useful split is not by vendor but by **where the agent runs** and **who drives it**. *Local, interactive* agents run on the developer's machine, in a terminal (Claude Code, Codex CLI, OpenCode, Aider) or inside an editor (Cursor/Grok Build, Cline, Kilo Code, Junie), and a person watches and approves each step. *Cloud, asynchronous* agents run in a vendor-managed VM or container (Claude Code on the web, Codex cloud, GitHub Copilot cloud agent, Devin, Cursor/Grok Build cloud agents), take a task, keep working after the laptop closes, and come back with a branch or pull request. *Event-driven* agents are started by something other than a person typing: an issue assignment, an `@mention` in a pull request or Slack, a schedule or a CI failure. *App builders* (Replit, Lovable, Bolt, v0) target people who want a running app rather than a diff, and host the result. Above all of these sits a newer layer of *orchestrators* that run many agents in parallel and manage their output, which is what people mean by a "software factory". Almost every serious tool now spans more than one of these modes, so the categories describe ways of working rather than products. Two cross-cutting standards matter: the Model Context Protocol (MCP) for connecting agents to tools, and the Agent Client Protocol (ACP) for plugging an agent into an editor.

```mermaid
flowchart LR
    subgraph Who_drives[Who drives]
        H[Person at the keyboard]
        E[Event: issue, PR mention, schedule, CI]
        O[Orchestrator running many agents]
    end
    subgraph Where[Where it runs]
        L1[Local terminal]
        L2[Local editor or IDE]
        C1[Vendor cloud VM or container]
        C2[Your own cloud or CI runner]
        B[Hosted app builder]
    end
    H --> L1
    H --> L2
    H --> B
    H --> C1
    E --> C1
    E --> C2
    O --> L1
    O --> C1
    O --> C2
```

## 1. Commercial agents

"Runs where" uses: **T** terminal, **I** IDE or editor, **D** desktop app, **W** web or cloud (asynchronous), **PR** pull-request or issue bot, **CI** CI/CD pipeline.

| Product | Maker | Runs where | Models | Notable architecture | Primary source |
|---|---|---|---|---|---|
| Claude Code | Anthropic | T, I (VS Code, JetBrains), D, W, PR, CI, Slack | Claude models; the CLI, VS Code and JetBrains surfaces also support third-party providers | All surfaces share one engine, so `CLAUDE.md`, settings and MCP servers carry across. Subagents each run in their own context window with their own tools and model, in the foreground or background; "agent teams" coordinate separate sessions. Hooks, skills, MCP. Cloud sessions run on Anthropic-managed infrastructure (or an organisation's self-hosted environment) and keep running after the laptop closes. Optional OS-level Bash sandbox, which the docs say is "not a security boundary". Source is not open: licence is "All rights reserved", subject to commercial terms. | [Overview](https://code.claude.com/docs/en/overview), [subagents](https://code.claude.com/docs/en/sub-agents), [cloud](https://code.claude.com/docs/en/claude-code-on-the-web), [sandboxing](https://code.claude.com/docs/en/sandboxing), [licence](https://github.com/anthropics/claude-code/blob/main/LICENSE.md) |
| OpenAI Codex | OpenAI | T (CLI), I (extension), D (ChatGPT desktop app), W (Codex cloud), PR (code review) | OpenAI models | Local CLI and IDE extension are sandboxed by OS mechanisms: Seatbelt on macOS, `bubblewrap` on Linux and WSL2, a native sandbox on Windows; modes `read-only`, `workspace-write` (default) and `danger-full-access`. Cloud tasks each get an isolated workspace from a reusable "environment"; when public internet is off, only a managed allowlist is reachable. Subagents, MCP, `AGENTS.md`. Open source: CLI, SDK, app server, the base cloud image `codex-universal`; not open: IDE extension and Codex cloud. | [Docs index](https://learn.chatgpt.com/docs/llms.txt), [cloud](https://learn.chatgpt.com/docs/cloud.md), [sandboxing](https://learn.chatgpt.com/docs/sandboxing.md), [open source parts](https://learn.chatgpt.com/docs/open-source.md) |
| GitHub Copilot (incl. cloud agent, CLI) | GitHub (Microsoft) | I, T (Copilot CLI), W, PR, CI | Several vendors' models, chosen per plan and policy; BYOK in the CLI | The agent that works on GitHub (docs now say "cloud agent", earlier "coding agent") runs in an ephemeral environment, either GitHub Actions or a cloud sandbox; each Actions-based session is capped at 59 minutes, one branch and one pull request per task. Repository and personal MCP servers; the GitHub MCP server is scoped to the working repository by default. Agent HQ / "mission control" (October 2025) lets third-party agents such as Claude and Codex run from GitHub. Copilot CLI is distributed under a proprietary licence that allows redistribution of unmodified copies. | [Cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent), [environment](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/customize-the-agent-environment), [Agent HQ](https://blog.github.com/news-insights/company-news/welcome-home-agents/), [CLI licence](https://github.com/github/copilot-cli/blob/main/LICENSE.md) |
| Grok Build (formerly Cursor) | Anysphere, now a SpaceX subsidiary | I (VS Code fork), D (Agents Window), T (`grok`), W (cloud agents), PR, Slack | Own models plus third-party (the announcement names Anthropic, Google and open models) | Cursor 2.0 (October 2025) added parallel agents on git worktrees or remote machines. Cloud agents run each agent in its own isolated Ubuntu VM, configured by a Dockerfile, or on "My Machines" (your own hardware). Subagents, MCP, ACP. On 30 November 2026 Cursor was renamed Grok Build; `@Cursor` integrations became `@Build` from 7 December. The `grok` terminal harness is open source (Apache-2.0). | [Rename](https://grok.com/news/cursor-is-now-grok-build), [docs](https://docs.grok.com/build), [cloud agents](https://cursor.com/docs/cloud-agent), [Cursor 2.0](https://cursor.com/blog/2-0), [grok-build repo](https://github.com/xai-org/grok-build) |
| Devin and Devin Desktop (formerly Windsurf) | Cognition | W (Devin cloud agent), D/I (Devin Desktop), T (Devin for Terminal), Slack/Teams, PR | Multiple models; the launch post says Devin uses "the best model for each task" without naming them | Devin works in a workspace with shell, IDE and browser; tasks come from Slack/Teams, the web app, the API, tickets, or a `/handoff` from the CLI. Devin Desktop (2 June 2026) is "the next generation of Windsurf", built on its IDE, with an Agent Command Center for local and cloud agents and "Spaces" for shared context; it hosts any ACP agent. | [Devin docs](https://docs.devin.ai/), [Devin Desktop launch](https://cognition.com/blog/introducing-devin-desktop) |
| Google Antigravity (App, IDE, CLI, SDK) | Google | D, I, T, W | Gemini models; at its November 2025 launch it also offered Claude Sonnet 4.5 and GPT-OSS (press report) | Agent-first: a Manager surface orchestrates several agents across workspaces. Antigravity CLI (19 May 2026) is written in Go, runs background subagents, and shares a harness with the desktop app. Free for individuals per the product page. | [Product page](https://antigravity.google/), [Gemini CLI transition](https://developers.googleblog.com/en/an-important-update-transitioning-gemini-cli-to-antigravity-cli/), [launch coverage](https://venturebeat.com/ai/google-antigravity-introduces-agent-first-architecture-for-asynchronous) |
| Google Jules | Google | W, PR | Gemini | Asynchronous GitHub agent. **Being shut down**: read-only since 11 November 2026, winds down on 31 December 2026; Google points users to Antigravity. | [Jules changelog](https://jules.google/docs/changelog) |
| Kiro (and Amazon Q Developer) | AWS | I, T, W, D (Kiro Crew), mobile, CI | Claude, GPT and open-weight models, or "Auto" routing | Spec-driven development (specs written before code, checked after), hooks, checked multi-step workflows, cloud sessions, triggers from Slack, GitHub/GitLab issues, schedules and CI failures. Kiro Crew (30 November 2026) adds persistent personal or shared agent environments with memory and skills. Amazon Q Developer IDE plugins reach end of support on 30 April 2027 and AWS points users to Kiro. | [Kiro](https://kiro.dev/), [Kiro Crew](https://kiro.dev/blog/crew-for-teams/), [Q Developer end of support](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html) |
| JetBrains Junie | JetBrains | I (JetBrains IDEs), T (Junie CLI), CI (GitHub Action, GitLab), local models | Model of your choice; BYOK at provider rates or JetBrains AI credits | Left beta in June 2026; the IDE connection was rebuilt on ACP (per JetBrains' own blog listing). The standalone Junie plugin stopped working on 3 December 2026 in favour of the new integration. | [Junie](https://junie.jetbrains.com/), [GA post](https://blog.jetbrains.com/junie/2026/06/junie-coding-agent-out-of-beta/), [repo](https://github.com/JetBrains/junie) |
| Replit Agent | Replit | W (browser workspace) | Not named; Free / Auto / Power / Max modes with model routing | Builds whole projects from a prompt; checkpoints for rollback; tests its own work; kanban task list; background tasks (1 on Core, 10 on Pro); several artefacts share one backend. | [Docs](https://docs.replit.com/replitai/agent) |
| Lovable | Lovable | W, plus desktop and mobile apps | Not named | Full-stack web apps from prompts, published to a live URL; Git sync to GitHub, GitLab, Bitbucket or Azure DevOps; has its own MCP server. | [Docs](https://docs.lovable.dev/introduction/welcome) |
| Bolt | StackBlitz (inferred from site footer) | W | Automatic routing; Standard and Max agents | Hosted builder with Bolt Cloud for hosting, databases and auth. The open source sibling `bolt.diy` (MIT) runs on StackBlitz WebContainers, which carry separate commercial terms. | [bolt.new](https://bolt.new/), [bolt.diy](https://github.com/stackblitz-labs/bolt.diy) |
| v0 | Vercel | W | Not named | Rebuilt on 3 February 2026 around a sandbox runtime that can import any GitHub repository; each chat gets a branch and can open a pull request. | [Introducing the new v0](https://vercel.com/blog/introducing-the-new-v0) |
| Augment (Auggie CLI, IDE extensions, Cosmos) | Augment Code | T, I (VS Code, JetBrains, Vim/Neovim), W (Cosmos) | Not stated on the pages checked | Built around a codebase "context engine", also offered as an MCP server. Cosmos is the platform for long-running, multi-step work with durable environments and scheduled automations; Augment calls its own pipeline a "software factory". | [llms.txt](https://www.augmentcode.com/llms.txt), [Context Engine MCP](https://www.augmentcode.com/blog/context-engine-mcp-now-live), [software factory post](https://www.augmentcode.com/blog/beyond-ai-coding-agents-how-we-built-augments-software-factory) |
| Amp | Amp (spun out of Sourcegraph, 2 December 2025) | W (each thread gets a cloud machine, an "orb"), T, D, mobile | Several models by task; the manual names GPT-5.6 and Claude Fable 5.2 | Threads can be shared; "Puck" launches and coordinates agents. | [Manual](https://ampcode.com/manual), [spin-out](https://ampcode.com/news/amp-inc) |
| Factory (Droid) | Factory | T (`droid`), D, W, mobile, SDK | "Model independence" is listed but not detailed | Custom droids are Markdown-defined subagents stored per project or per user; "Workstreams" run an orchestrator over a team of agents; Automations for triage, review, QA and incident response. | [Docs](https://docs.factory.com/welcome), [custom droids](https://docs.factory.com/harness/subagents) |
| Warp | Warp | T (agentic terminal), W (Oz cloud orchestration) | OpenAI GPT models plus open models (Kimi, MiniMax, Qwen) | The client became open source under AGPL on 28 April 2026, with OpenAI as founding sponsor; the status of the Oz cloud platform's source was not stated. | [Announcement](https://www.warp.dev/blog/warp-is-now-open-source), [repo](https://github.com/warpdotdev/warp) |
| Zed | Zed Industries | I | Its own agent plus any external agent | Created ACP, an open protocol between editors and agents. External agents (Claude, Codex, OpenCode, Copilot, Cursor, Pi and others) install from an ACP registry; Zed forwards MCP servers over ACP and does not bill for external agents. Editor source is GPL with some Apache-licensed parts. | [External agents](https://zed.dev/docs/ai/external-agents), [ACP](https://zed.dev/acp), [repo](https://github.com/zed-industries/zed) |

### Newcomers and changes in 2025–2026 worth knowing

- **Grok Build** replaces the Cursor name (above). The terminal harness `xai-org/grok-build` is Apache-2.0 ([repo](https://github.com/xai-org/grok-build)).
- **Kimi Code CLI** (Moonshot AI, MIT) replaced the archived Python Kimi CLI ([kimi-code](https://github.com/MoonshotAI/kimi-code), [archived kimi-cli](https://github.com/MoonshotAI/kimi-cli)).
- **Qwen Code** (Alibaba's Qwen team, Apache-2.0): terminal, IDE and desktop agent with MCP and subagents, multi-model ([repo](https://github.com/QwenLM/qwen-code)).
- **Mistral Vibe** (Mistral, Apache-2.0): a minimal CLI agent ([repo](https://github.com/mistralai/mistral-vibe)).
- **Pi** (Earendil Works, MIT): "a minimal, extensible agent harness"; listed by Zed and OpenHands as a supported external agent ([repo](https://github.com/earendil-works/pi)).
- **Crush** (Charm): terminal agent under the Functional Source Licence 1.1 with MIT future licence, which is source-available rather than open source today ([repo](https://github.com/charmbracelet/crush)).

## 2. Open source agents

Stars and last push are from the GitHub API on 18 December 2026.

| Project | Maker | Licence | Runs where | Models | Notable architecture | Status |
|---|---|---|---|---|---|---|
| [OpenHands](https://github.com/OpenHands/OpenHands) (formerly OpenDevin) | All Hands AI and community | MIT | Local, Docker, VMs, self-hosted server, OpenHands Cloud | Any LLM | The repo now centres on "Agent Canvas", a self-hosted control centre that runs OpenHands or any ACP agent (Claude Code, Codex, Gemini, Pi, OpenCode) across local, remote and cloud backends, with automations from Slack, GitHub and Linear. The README warns that the unsandboxed install gives the agent full filesystem access. [Paper](https://arxiv.org/abs/2407.16741) (ICLR 2025). | Active, ~96k stars |
| [SWE-agent](https://github.com/SWE-agent/SWE-agent) | Princeton and Stanford | MIT | Local or Docker, research harness | Any | Introduced the "agent-computer interface": tools designed for the model rather than for a person ([paper](https://arxiv.org/abs/2405.15793)). README now recommends mini-SWE-agent instead. | Maintained, superseded |
| [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) | same team | MIT | Local, Docker/Podman, Singularity, bubblewrap | Any via litellm and others | About 100 lines of Python; **bash is its only tool**; linear message history; each action is an independent `subprocess.run`, so swapping in `docker exec` sandboxes it. A useful baseline because it removes the harness as a variable. | Active, v2 |
| [Aider](https://github.com/Aider-AI/aider) | Paul Gauthier and community | Apache-2.0 | T | Any | Git-centred pair programmer, commits each change. | Last release v0.86.0 (August 2025); last push May 2026 |
| [Cline](https://github.com/cline/cline) | Cline | Apache-2.0 | I (VS Code), T (headless for CI), desktop, SDK | Any | Approve-each-step agent in the editor; MCP. | Active, ~72k stars |
| [Roo Code](https://github.com/RooCodeInc/Roo-Code) | Roo Code | Apache-2.0 | I | Any | Fork of Cline with "modes" (Code, Architect, Ask, Debug, custom). | **Archived** (last push 15 May 2026) |
| [Kilo Code](https://github.com/Kilo-Org/kilocode) | Kilo | MIT | I (VS Code, JetBrains), T | 500+ models, provider rates with "zero markup" | Also offers a hosted Gas Town orchestrator ([SD Times](https://sdtimes.com/softwaredev/gas-town-by-kilo-multi-agent-orchestrator-now-available/)). | Active, v2 branch |
| [Continue](https://github.com/continuedev/continue) | Continue Dev | Apache-2.0 | I, T | Any | Final 2.0.0 release; README: "no longer actively maintained and is read-only". The site says "Continue was acquired by Cursor". | **Read-only** |
| [goose](https://github.com/aaif-goose/goose) | Block, now under the Agentic AI Foundation | Apache-2.0 | D, T, embeddable over ACP | Any, including in-process local models | Built on "oi-kit", reusable Rust agent components. goose was a founding project of the Linux Foundation's [Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) (9 December 2025) alongside MCP and `AGENTS.md`. | Active, ~58k stars |
| [OpenCode](https://github.com/anomalyco/opencode) | Anomaly (repo moved from `sst/opencode`) | MIT | T, desktop app (beta) | Any | Terminal UI agent, listed as an ACP external agent in Zed. | Active, ~234k stars |
| [Codex CLI](https://github.com/openai/codex) | OpenAI | Apache-2.0 | T | OpenAI models, other providers configurable | Rust; OS sandboxing as above; the cloud product is closed. | Active, ~139k stars |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | Google | Apache-2.0 | T | Gemini | Google moved consumer users to Antigravity CLI on 18 June 2026; Gemini CLI stays usable with paid API keys ([Google blog](https://developers.googleblog.com/en/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)). The repo still receives pushes. | Active, consumer tier withdrawn |
| [Plandex](https://github.com/plandex-ai/plandex) | Plandex | MIT | T, self-hosted server | Any | Plan-and-apply workflow for large changes with a sandboxed diff. README: Plandex Cloud "winding down as of 10/3/2025". | Last push October 2025 |
| [Tabby](https://github.com/TabbyML/tabby) | TabbyML | Repo-level licence not detected by GitHub | Self-hosted server | Local models on consumer GPUs | Self-hosted completion and chat, an on-premises alternative to Copilot. | **Archived** (last push 30 June 2026) |
| [Gas Town](https://github.com/gastownhall/gastown) | Steve Yegge and community | MIT | T (tmux), self-hosted | Drives Claude Code and others | Orchestrator for many coding-agent sessions; see section 3. | Active, ~19k stars |
| [bolt.diy](https://github.com/stackblitz-labs/bolt.diy) | StackBlitz Labs | MIT | Browser | Any | Open source version of Bolt. | Active |

## 3. "Software factories": running many agents in parallel

**What the term means.** In 2026 "software factory" has come to mean a delivery pipeline in which coding agents take work from a queue, build it, test it and open pull requests, mostly in parallel, while people set intent, write the checks and decide what ships. The term is older, and in US defence usage means DevSecOps platform teams with no AI meaning ([essert.io comparison](https://essert.io/what-is-a-software-factory/), a secondary source). Several vendors use it about themselves; it is a marketing term as well as a description, so read each use for what is actually automated.

Three concrete examples with primary sources, from most to least human review:

1. **Augment's factory** (September 2026): work moves Requirements → Ticket → PR → Prod; named agents draft designs, write pull requests, triage feedback and investigate incidents; a "Risk Analyzer" auto-approves low-risk pull requests; humans review a design report and runtime evidence and make the final merge decision ([Augment](https://www.augmentcode.com/blog/beyond-ai-coding-agents-how-we-built-augments-software-factory)).
2. **Gas Town** (January 2026): an open source orchestrator for running 20 to 30 Claude Code sessions with role-named agents, built in Go on tmux and git-backed state ([repo](https://github.com/gastownhall/gastown); scale figure from [secondary coverage](https://cloudnativenow.com/features/gas-town-what-kubernetes-for-ai-coding-agents-actually-looks-like/)).
3. **StrongDM's "Software Factory"** (February 2026), the "dark factory" end: rules that code "must not be written by humans" and "must not be reviewed by humans"; end-to-end "scenarios" are kept outside the codebase as a holdout set the agents cannot see; behavioural clones of third-party services (Okta, Jira, Slack) for testing; a target of about US$1,000 of tokens per engineer per day. Simon Willison, who reported it, questions the no-review rule given LLMs' "inhuman mistakes" and the cost ([Willison](https://simonwillison.net/2026/Feb/7/software-factory/)). Critics point to reward hacking, such as agents writing tests that always pass ([Stanford Law CodeX](https://law.stanford.edu/2026/02/08/built-by-agents-tested-by-agents-trusted-by-whom/)).

**The building blocks** that vendors now ship for this, each sourced above: isolated cloud VMs or containers per task (Cursor/Grok Build, Codex cloud, Claude Code cloud sessions, Amp orbs); git worktrees for parallel local agents (Cursor 2.0); event triggers from issues, PR mentions, Slack, schedules and CI (Copilot, Claude Code, Kiro, Devin, OpenHands); multi-agent dashboards (GitHub Agent HQ mission control, Devin Desktop's Agent Command Center, Antigravity's Manager, OpenHands Agent Canvas, Factory Workstreams); and PR-review agents that check the other agents' output.

**Consolidation around orchestration.** Meta bought Conductor, a Mac app for running several Claude Code or Codex agents in isolated copies of a repository, in November 2026 and is winding the product down ([TechCrunch](https://techcrunch.com/2026/11/04/meta-acquires-ai-coding-startup-conductor/), [Conductor](https://www.conductor.build/)). OpenAI agreed to buy Ona (formerly Gitpod) on 11 June 2026 to let Codex agents run for hours or days in persistent environments, including in the customer's own cloud ([OpenAI](https://openai.com/index/openai-to-acquire-ona)).

```mermaid
flowchart LR
    Q[Queue: issues, tickets, alerts] --> P[Planner or orchestrator]
    P --> A1[Agent in VM 1]
    P --> A2[Agent in VM 2]
    P --> A3[Agent in VM n]
    A1 --> PR[Pull requests]
    A2 --> PR
    A3 --> PR
    PR --> R[Review agents and tests]
    R -->|light factory| H[Human merge decision]
    R -->|dark factory| M[Merge without human review]
```

## 4. Benchmarks and why to distrust headline numbers

| Benchmark | What it measures | Notes |
|---|---|---|
| [SWE-bench](https://arxiv.org/abs/2310.06770) (2023) | 2,294 real GitHub issues from 12 Python repositories; the patch must make the hidden tests pass | Variants on [swebench.com](https://www.swebench.com/): Full, Lite, Verified, Multilingual, Multimodal, and a "bash only" view. |
| [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) (August 2024) | 500 tasks screened by 93 developers; 68.3% of sampled tasks were filtered out as underspecified or badly tested | On 23 February 2026 OpenAI [stopped reporting it](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/): frontier models could reproduce gold patches (contamination), and 59.4% of 138 audited hard problems had material test or description flaws. |
| SWE-bench Pro (Scale AI) | Harder, multi-language tasks | OpenAI first recommended it, then on 8 July 2026 [withdrew the recommendation](https://openai.com/index/separating-signal-from-noise-coding-evaluations) after estimating that about 30% of its 731 public tasks are broken. |
| [Terminal-Bench](https://github.com/harbor-framework/terminal-bench) | Hard tasks in a sandboxed terminal, each with its own environment, human solution and tests | The 2.0 paper has 89 tasks ([arXiv 2601.11868](https://arxiv.org/abs/2601.11868)). Now a "continuous" benchmark run through the Harbor framework, with versions published to a hub. |

Caveats that apply to every score you will see:

- **It measures model plus harness.** The same model scores differently in different agents, which is why mini-SWE-agent exists as a fixed, minimal harness ([README](https://github.com/SWE-agent/mini-swe-agent)).
- **Self-reported numbers are not comparable.** Vendors choose the subset, the number of attempts, the time and token budget and the harness. Treat a number on a product page as a claim, not a measurement.
- **Contamination and broken tests** are documented for both Verified and Pro by the organisation that once championed them (above).
- **Leaderboards disagree.** Different hosts of the same Terminal-Bench version rank agents differently (see Loose ends). This document deliberately does not rank products.

## 5. Market notes (sourced events only)

- **Windsurf, July 2025.** OpenAI's bid for Windsurf collapsed; Google paid about US$2.4 billion for a non-exclusive licence and hired the CEO and key staff; Cognition then bought the remaining product, brand and team ([TechCrunch](https://techcrunch.com/2025/07/14/cognition-maker-of-the-ai-coding-agent-devin-acquires-windsurf/), [Bloomberg](https://www.bloomberg.com/news/articles/2025-07-14/ai-startup-cognition-to-buy-windsurf-after-google-licensing-deal)). Cognition renamed Windsurf to Devin Desktop on 2 June 2026 ([Cognition](https://cognition.com/blog/introducing-devin-desktop)).
- **Cursor and SpaceX, 2026.** SpaceX exercised an option to buy Cursor in an all-stock deal valued at about US$60 billion, closed on 14 August 2026 ([Cursor blog, 14 August 2026](https://cursor.com/blog/joining-spacex): "Cursor has officially been acquired by SpaceX"; [Wikipedia, citing the SEC 8-K](https://en.wikipedia.org/wiki/Cursor_(company)), [Bloomberg Law](https://news.bloomberglaw.com/mergers-and-acquisitions/spacex-completes-its-60-billion-cursor-acquisition)); renamed Grok Build on 30 November 2026 ([Grok](https://grok.com/news/cursor-is-now-grok-build)). On 18 December 2026 cursor.com carried the banner "Cursor is now Grok Build." and `cursor.com/docs` redirected to `docs.grok.com/build` (checked in the review pass). Before that Cursor bought Graphite (December 2025) and Continue (2026) ([TechCrunch on Graphite](https://techcrunch.com/2025/12/19/cursor-continues-acquisition-spree-with-graphite-deal/), [continue.dev](https://continue.dev/)). In March 2026 Cursor acknowledged its Composer 2 model was built on Moonshot's Kimi ([TechCrunch](https://techcrunch.com/2026/03/22/cursor-admits-its-new-coding-model-was-built-on-top-of-moonshot-ais-kimi/)).
- **Amp** left Sourcegraph as an independent company on 2 December 2025 ([Amp](https://ampcode.com/news/amp-inc)).
- **Google** replaced Gemini CLI for consumer users with Antigravity CLI (June 2026) and is shutting Jules on 31 December 2026 (sources above).
- **AWS** is retiring Amazon Q Developer IDE plugins on 30 April 2027 in favour of Kiro (source above).
- **Shutdowns of open source tools:** Roo Code archived (May 2026), Continue read-only, Tabby archived, Plandex Cloud wound down (October 2025) (repositories above).
- **Standards moved to neutral homes:** MCP, goose and `AGENTS.md` went to the Agentic AI Foundation in December 2025 ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)).

**Pricing, in broad terms.** Three models dominate. *Subscription with usage limits*: Claude Code cloud sessions count against the plan's usage limits with no separate VM charge ([Anthropic](https://code.claude.com/docs/en/claude-code-on-the-web)). *Metered requests plus compute*: Copilot's agent consumes Actions minutes and premium requests ([GitHub](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)). *Bring your own key at provider rates*: Kilo Code and Junie advertise "zero markup" ([Kilo README](https://github.com/Kilo-Org/kilocode), [Junie](https://junie.jetbrains.com/)). Free individual tiers exist (Antigravity, Junie Lite). Exact prices change often and are not listed here.

## Loose ends

- **Cursor/Grok Build models and Bugbot.** The Grok Build docs page did not name Composer or list third-party models, and did not mention Bugbot; whether Bugbot survives the rename is unverified. The SEC 8-K link was taken from Wikipedia's citation and was not opened directly; the deal value (about US$60 billion) rests on it and on Bloomberg Law, not on Cursor's own post, which gives no figure.
- **Continue acquisition date.** Secondary sources give 16, 18 or 22 June 2026; continue.dev confirms the acquisition but gives no date.
- **Conductor shutdown dates** (cloud read-only 13 November, shutdown 20 November, Mac app in early 2027) come from secondary sources that disagree; only the acquisition itself is confirmed by TechCrunch and Conductor's site.
- **Ona deal closing.** OpenAI's announcement says the deal was pending regulatory approval. One comparison site claims Ona Cloud shut down on 31 October 2026; no primary source found for closing or shutdown.
- **Windsurf Cascade end of life** (one blog says 1 July 2026) is unconfirmed by Cognition's docs.
- **"Devin Local"** is named by secondary sources and Cognition's FAQ snippet in search results, but the launch post does not mention it.
- **Tabby** is archived per the GitHub API, but no announcement or reason was found. Its licence is not detected at repo level (GitHub reports `NOASSERTION`); not checked file by file.
- **Zed licence**: the repo has `LICENSE-GPL` and `LICENSE-APACHE` files; which parts fall under which (and whether AGPL applies to server parts) was not checked.
- **Warp**: which components stay closed (especially Oz) is not stated in the announcement; one secondary source says UI crates are MIT and the rest AGPL.
- **Antigravity CLI licence**: Google's post does not say whether it is open source.
- **Junie GA blog post** returned HTTP 403 when fetched; the June 2026 GA and the ACP rebuild come from JetBrains' blog listing as surfaced by search, not from reading the post. JetBrains "Air", named on the Junie page as the IDE entry point, was not researched.
- **Antigravity at launch** offering Claude Sonnet 4.5 and GPT-OSS comes from press coverage, not Google's own post.
- **Copilot CLI model list** (GA on 23 June 2026 per GitHub changelog title) and the current default models in Codex, Copilot and Claude Code change monthly and were not pinned. Secondary sources claim Codex's default became "GPT-6.3 Astra" on 11 December 2026; unverified.
- **Amp pricing**: a "Free Agent" bring-your-own-compute model from September 2026 appears only in secondary sources.
- **Terminal-Bench versions and leaderboards.** Snorkel's page lists versions up to 4.1 (November 2026) while tbench.ai still labels 2.0 as latest; Snorkel and Vals.ai rank different agents first on 4.1. Neither leaderboard was reconciled, and no score is quoted here.
- **SWE-bench leaderboard provenance** (which entries are run by the maintainers and which are submitted) could not be read from the truncated page.
- **Gas Town scale** (20 to 30 agents) and the Kilo-hosted version come from secondary coverage.
- **"Software factory" in Gartner research** (a September 2026 report is cited by vendor blogs) was not verified.
- **Launch dates** of Claude Code, Codex CLI and Copilot coding agent are well known but were not re-checked against primary sources today, so they are left out of the body.
- **Lovable, Replit, Bolt, v0 models**: none of their pages name the underlying models.
- **Factory and Augment model choice**: "model independence" (Factory) and Augment's model lineup are not detailed on the pages checked.
- **Press links that block automated fetching.** The Bloomberg (Windsurf) and TechCrunch (Graphite, Composer 2 and Kimi) articles return HTTP 403 to scripts. Their URLs and headlines come from search results, but their full text was not read. Reopen them in a browser before quoting anything beyond the headline.
