# Research: AI agents, coding agents and assistants

Started 2026-12-18 at Michael's request (logged in [`docs/question-inbox.md`](../../question-inbox.md)). The material is for learning first, then for a deep-dive article series like the Lucene and OpenSearch one.

Claude wrote these documents, with web research checked against primary sources (vendor docs, repositories, papers). They are not Michael's notes. Each one opens with how and when it was checked, and ends with "Loose ends": claims that could not be confirmed, sources that disagree, and anything likely to go stale. Anything in Loose ends is not to be quoted in an article until it has been checked again.

This field changes month to month. Treat every product fact as true on the date the document says it was checked, and check it again before publishing.

| # | Document | What it covers |
|---|---|---|
| 1 | [Coding agents landscape](01-landscape-coding-agents.md) | Commercial and open-source coding agents, assistants and "software factories" |
| 2 | [Frameworks, protocols and assistants](02-landscape-frameworks-protocols-assistants.md) | Agent SDKs and frameworks, MCP, A2A and other protocols, general and computer-use assistants |
| 3 | [Architecture](03-architecture.md) | The agent loop and the layers of a production agent, with reference architectures |
| 4 | [CS foundations](04-cs-foundations.md) | The computer science under it all, linked to the data structures built in this repo |
| 5 | [Frontier and future](05-frontier-and-future.md) | Measured trends, 2025–2026 research and open problems |
| 6 | [AWS agentic AI](06-aws-agentic-ai.md) | AWS's offering (Bedrock, AgentCore, Strands, Kiro and the rest), how AgentCore works, how it compares, and its links to OpenSearch |
| 7 | [Google agentic AI](07-google-agentic-ai.md) | Gemini, Vertex AI agent platform, ADK, A2A, Gemini Enterprise, Jules and the rest, and how Agent Engine works |
| 8 | [Microsoft agentic AI](08-microsoft-agentic-ai.md) | Foundry, Agent Framework, Copilot Studio, Microsoft 365 Copilot, GitHub Copilot, and how Foundry Agent Service works |
| 9 | [Three clouds side by side](09-three-cloud-comparison.md) | AWS, Google and Microsoft piece by piece: runtimes in numbers, memory, identity, retrieval, Java support and strategy. Built from 06–08 only, with no new claims |

## Review pass (2026-12-18)

Claude read the set against itself after the eight agents finished:

- `check-links.py` and `check-docs.py` pass. No GitHub-only alert syntax.
- **Cursor is now Grok Build.** Documents 01 and 03 both reported it; confirmed on cursor.com (the banner "Cursor is now Grok Build.", and the blog post of 14 August 2026, "Cursor has officially been acquired by SpaceX"). The deal value rests on secondary sources.
- **Google Agent Engine is now Agent Runtime.** 02 could not confirm it; 07 did, from Google's docs. 02 now points to 07. The date of the rename is still open (06 and 02 list it).
- **Microsoft Agent Framework 1.0** is dated 3 April 2026 by Microsoft and 2 April by InfoQ; 02 and 08 agree on that disagreement.
- **Project Mariner's shutdown** rests on press reports in both 02 and 07; no Google source was found.
- The session's web-search budget ran out while 06, 07 and 08 were being written. 07 did not cover Gemini Code Assist's enterprise features or Google's Q2 2026 earnings; 08 did not read Microsoft's earnings calls. These are gaps, not errors.

Not yet done: a second, independent check of the headline numbers in 05 (METR's doubling times, Epoch's rates) and of each document's most-quoted figures. Do it before any of them goes into an article.

## Next

Pick a few areas for deep dives (one document each, `1x-deep-dive-<slug>.md`), then decide where the series lives: a new catalogue file in `topics/` and, if it gets small builds in Java, a module of its own.
