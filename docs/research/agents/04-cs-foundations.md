# The computer science inside AI agents

Part 4 of the agents research set. It covers the parts of computer science that make an agent work: how a model reads and writes text, how inference servers keep it fast, how output is forced into a valid tool call, how training gives a model agentic skills, how agents reason and search, how they retrieve code and documents, how coding agents edit and test, the systems they run on, and how they are measured. Each topic gives the idea in plain language, why an agent needs it, the key sources, and the data structures and algorithms inside it. The reader builds DS&A in Java in this repo, so those links are spelled out.

## How this was checked

- Date: 2026-12-18.
- Papers: every arXiv id, title, first author and first-submission date was fetched from the arXiv API (`export.arxiv.org/api/query`) on this date. Abstracts were read for every paper cited. Where a claim comes from the body of a paper (a formula, a constant, a design detail), the PDF was downloaded and the passage searched for and read. Those claims name the section or the quoted wording.
- Papers that are not on arXiv (BM25, reciprocal rank fusion, product quantisation, Myers' diff, Wagner and Fischer, UCT) were checked against Crossref metadata by DOI. The reciprocal rank fusion paper's PDF was read for its constant.
- Documentation and source code were fetched directly: the vLLM design document, the llguidance README and the aider source were read at the commits named in the references; Lucene files at the tag `releases/lucene/10.6.1`; man pages, the Git book, the LSP and MCP specifications, Anthropic's and OpenAI's pages on the same date.
- The "DS&A inside" notes are of two kinds. Where the source says it (for example "a radix tree", "a doubly linked list", "a skip list"), the source is cited. Where the note is this document's own reading of how one would build the thing (for example "a bounded heap is one way to keep the beam"), it is marked *(our reading)*. Those are engineering suggestions, not claims about any paper.
- Throughput and accuracy numbers are the authors' own reported results. They have not been reproduced here.

## The map

```mermaid
flowchart LR
    subgraph Model
        T[Tokeniser: BPE] --> E[Embeddings]
        E --> A[Transformer: attention]
        A --> D[Decoding: sampling, beam, constrained]
    end
    subgraph Serving
        KV[KV cache: paged blocks] --- PC[Prefix cache: hash chain or radix tree]
        KV --- SD[Speculative decoding]
    end
    subgraph Agent loop
        R[Reason] --> ACT[Act: tool call or code]
        ACT --> OBS[Observe: tool output, tests]
        OBS --> R
    end
    D --> R
    A --- KV
    ACT --> RET[Retrieval: BM25, HNSW, repo map, LSP]
    ACT --> SB[Sandbox: namespaces, seccomp, microVM]
    ACT --> VC[Git: content-addressed objects, worktrees]
    OBS --> EV[Evaluation: pass@k, contamination, judges]
```

---

## 1. How a model reads and writes text

### 1.1 Tokenisation and byte-pair encoding

**The idea.** A model does not see characters or words. It sees integer ids for pieces of text called tokens. Byte-pair encoding (BPE) builds the vocabulary of pieces: start from single symbols, count every adjacent pair in the training text, merge the most frequent pair into a new symbol, and repeat until the vocabulary is the size you want. Sennrich, Haddow and Birch adapted this from a data-compression technique (Gage, 1994) to translation; their paper says they "iteratively count all symbol pairs and replace each occurrence of the most frequent pair" [2]. GPT-2 runs BPE over bytes rather than Unicode characters, so the base vocabulary is only 256 and any string can be encoded; its vocabulary is 50,257 [3]. SentencePiece trains subword models straight from raw sentences without pre-splitting into words [4].

**Why an agent needs it.** Everything an agent pays for and every limit it hits is counted in tokens: the context window, the prompt cache minimum, price, and the budget a repo map must fit into (section 6.5). A JSON tool call is a sequence of tokens, and a token may cover half a key and a quote mark, which is exactly what makes constrained decoding hard (section 3).

**DS&A inside.**
- Training: a frequency table of pairs (a hash map from pair to count) and repeated "find the maximum", which a priority queue with lazy deletion serves well *(our reading)*.
- Encoding: apply merges in rank order; a trie over the vocabulary gives longest-prefix lookups *(our reading)*. The repo's catalogue already lists this as "needs: trie, priority queue" in [`topics/machine-learning.md`](../../../topics/machine-learning.md).

### 1.2 Embeddings

**The idea.** Each token id indexes a row in a matrix of learned vectors. Words used in similar contexts end up near each other. Mikolov et al. showed such vectors can be learned cheaply at scale and capture syntactic and semantic similarity [5].

**Why an agent needs it.** The same idea, applied to whole passages, powers dense retrieval (section 6.2): embed the query, embed the documents, and find the nearest vectors.

**DS&A inside.** A lookup table (an array of vectors indexed by token id); similarity is a dot product or cosine.

### 1.3 The transformer and attention

**The idea.** The transformer replaces recurrence with attention [1]. For each position, the model forms a query vector and compares it with key vectors of every position it may see; the scores, passed through a softmax, weight a sum of value vectors. The paper's formula is `Attention(Q, K, V) = softmax(QKᵀ / √d_k) V`, scaled by `1/√d_k` to keep the softmax out of regions with tiny gradients [1]. A decoder-only language model applies this with a causal mask so a position cannot see later ones.

**Why an agent needs it.** Attention is how the model "looks back" over the system prompt, tool definitions, tool results and its own earlier reasoning. Its cost grows with the square of the sequence length in naive form [21], which is why long agent transcripts are expensive and why sections 2.1 and 2.7 exist.

**DS&A inside.** Dense matrix multiplication; a softmax; the causal mask is a lower-triangular matrix.

### 1.4 Autoregressive decoding, sampling and beam search

**The idea.** The model produces one token at a time: run the network, get a probability for every token in the vocabulary, choose one, append it, repeat. How you choose matters:

- **Greedy**: take the most likely token.
- **Temperature**: divide the scores by a temperature before the softmax. Lower makes the distribution sharper, higher flatter; Holtzman et al. trace the idea to Ackley et al. (1985) [6].
- **Top-p (nucleus) sampling**: sample only from the smallest set of tokens whose probability adds up to `p`, cutting the "unreliable tail" [6].
- **Beam search**: keep the `k` best partial sequences at each step instead of one. The original transformer used a beam of 4 for translation [1]. PagedAttention shares KV cache blocks between beams [8].

**Why an agent needs it.** Self-consistency (section 5.2) and best-of-N need diverse samples, so they rely on temperature or top-p. Tool calls want low randomness. Constrained decoding (section 3) works by masking tokens before this choice.

**DS&A inside.**
- Top-p: sort by probability (or partial sort) and take a prefix sum until it passes `p` *(our reading)*.
- Beam search: keep the best `k` candidates out of `k × |V|` expansions. A bounded min-heap of size `k` is one way to do it *(our reading)*; this is the repo's "Top-k with a heap" in [`topics/algorithms.md`](../../../topics/algorithms.md).
- Sampling from a categorical distribution: prefix sums and a binary search over them *(our reading)*.

---

## 2. Inference systems: what makes a model fast enough for agents

An agent makes many calls, each with a long and mostly repeated prefix (system prompt, tools, history). Serving systems exploit exactly that.

### 2.1 The KV cache

**The idea.** When generating token `t`, the keys and values of tokens `0..t-1` do not change. Storing them, rather than recomputing them, turns each step into "compute one new row and attend over the stored ones". The memory is large: for the 13-billion-parameter OPT model, one token's KV cache is 800 KB, calculated in the vLLM paper as 2 (key and value) × 5120 (hidden size) × 40 (layers) × 2 bytes (FP16), so one 2048-token request can need 1.6 GB [8].

Multi-query attention shares one set of keys and values across all heads, cutting the size of these tensors and the memory bandwidth of decoding [26]. Grouped-query attention sits between the two, with more than one but fewer key-value heads than query heads [27].

**Why an agent needs it.** Every turn of an agent's loop appends to a long context. Without the KV cache each new token would redo the whole prefix.

**DS&A inside.** Per sequence, per layer, an append-only array of key and value vectors indexed by position. The memory per token is a simple product, which makes it easy to simulate (see the build order).

### 2.2 PagedAttention and vLLM

**The idea.** Before vLLM, systems reserved one contiguous chunk per request for its maximum length. Kwon et al. found only 20.4% to 38.2% of KV cache memory held real token state in existing systems, because of internal and external fragmentation [8]. PagedAttention borrows virtual memory from operating systems: split each request's KV cache into fixed-size blocks, allocate them on demand, and keep a **block table** mapping each request's logical blocks to physical blocks. Requests can share physical blocks, and a shared block is copied only when one sharer writes to it (**copy-on-write**), which the paper uses for parallel sampling and beam search [8]. Reported result: 2 to 4 times the throughput of FasterTransformer and Orca at the same latency [8].

**DS&A inside.** A page table (array from logical to physical block), a free list of blocks, reference counts, copy-on-write. All of these are buildable in Java in an afternoon.

### 2.3 Continuous batching

**The idea.** A batch of requests finishes at different times. Orca schedules work "at the granularity of iteration" (one decoding step) rather than whole requests, so a finished request leaves the batch and a waiting one joins at the next step [9]. Orca also introduced selective batching, batching only some operations [9]. This iteration-level scheduling is what later systems call continuous batching; SGLang's paper discusses its cache in "the continuous batching setting" [10].

**DS&A inside.** A scheduler loop over a waiting queue and a running set, re-planned every step.

### 2.4 Prefix caching: hash chains in vLLM, a radix tree in SGLang

**The idea.** Many requests share a prefix: the same system prompt and tools, or the same conversation so far. Keep the KV cache of finished requests and reuse it when a new request starts with the same tokens.

- **vLLM: a chain of block hashes.** vLLM hashes each full KV block from its parent block's hash, the block's own tokens, and extras such as LoRA ids, image hashes and an optional per-tenant `cache_salt` [11]. Because each hash includes its parent's, equal hashes mean equal prefixes, which is the same trick as a hash chain or Git's object ids (section 8.2). Since v0.11 the default hash is SHA-256 to avoid collisions [11]. Free blocks sit in a **doubly linked list** threaded through the block objects themselves, so a block can be removed from the middle in O(1); a **map from hash to block** finds cached blocks; the head of the free queue is the least recently used block and is evicted first [11]. A finished request's blocks are added to the queue in reverse order because the last block "is less likely to be reused" [11].
- **SGLang: RadixAttention.** SGLang keeps the cached KV tensors for all requests in a **radix tree** keyed by token sequences, where an edge can carry a run of tokens rather than one [10]. Eviction is LRU over **leaves** first, so shared ancestors stay until they become leaves themselves; a node used by a running request has a non-zero **reference count** and cannot be evicted [10]. A cache-aware scheduler sorts waiting requests by matched prefix length ("longest-shared-prefix-first"), which the paper shows is equivalent to a depth-first search order over the tree [10]. SGLang reports up to 6.4 times the throughput of other systems on workloads including agent control and multi-turn chat [10].
- **Hosted APIs.** Anthropic's prompt caching needs an exactly identical prefix; the prefix is built in the order tools, then system, then messages, so changing a tool definition invalidates everything after it. The default lifetime is 5 minutes, refreshed on each use, with a 1-hour option; there is a model-dependent minimum length (512 to 4,096 tokens on the date checked); cache writes cost 1.25 times the base input price for 5 minutes and 2 times for 1 hour, and reads 0.1 times by default, with lower read prices for some models [12].

**Why an agent needs it.** An agent resends almost the same prompt on every turn. Prefix caching is what makes a long agent loop affordable, and it explains rules agent builders follow, such as never editing the tool list mid-conversation.

**DS&A inside.** This is the strongest link in the set to the repo:
- vLLM's free queue plus hash map *is* an LRU cache, the same "map from key to a node in a doubly linked list" Michael built in W015 ([LRU cache](../../../challenges/src/main/java/learn/challenges/lrucache/README.md)).
- SGLang's cache is a compressed (radix) trie with reference counts and leaf-first LRU eviction; see "Compressed (radix) trie" in [`topics/data-structures.md`](../../../topics/data-structures.md).

```mermaid
flowchart TD
    root((root)) -->|"You are a helpful assistant."| sys[node: system prompt]
    sys -->|"Tools: search, run_tests"| tools[node: tool list]
    tools -->|"Fix the failing test"| a[leaf: request A]
    tools -->|"Explain this stack trace"| b[leaf: request B]
    sys -->|"Translate to French"| c[leaf: request C]
```

*A radix tree of token runs, as in RadixAttention [10]. Requests A and B share the KV cache of the system prompt and tool list; when memory runs low, leaves A, B and C are evicted before their shared ancestors.*

### 2.5 Speculative decoding

**The idea.** A small draft model guesses several tokens; the large target model checks them all in one parallel pass. With draft distribution `q` and target `p`, a drafted token `x` is kept if `q(x) ≤ p(x)`, otherwise rejected with probability `1 − p(x)/q(x)` and resampled from `norm(max(0, p − q))`, which provably leaves the output distributed exactly as `p` [13]. Leviathan et al. report 2 to 3 times faster decoding on T5-XXL with identical outputs [13]; Chen et al. independently report 2 to 2.5 times on Chinchilla 70B [14].

**DS&A inside.** Rejection sampling; a verify-and-rollback loop that truncates the KV cache to the last accepted token *(our reading)*.

### 2.6 Quantisation

**The idea.** Store weights in fewer bits. LLM.int8() halves inference memory with 8-bit matrix multiplication, handling outlier features separately [15]. GPTQ quantises a 175-billion-parameter model to 3 or 4 bits in about four GPU hours using approximate second-order information [16]. AWQ protects the roughly 1% of weights that matter most, chosen by looking at activations rather than weights [17].

**Why an agent needs it.** It decides whether a model fits on the hardware available, and so whether an agent can run locally.

**DS&A inside.** Bit packing and per-block scale factors; rounding *(our reading)*.

### 2.7 Long context: RoPE scaling and FlashAttention

**The idea.**
- **Rotary position embedding (RoPE)** encodes a token's position by rotating its query and key vectors, so their dot product depends on relative position [18].
- **Position interpolation** extends a RoPE model's window (to 32,768 for LLaMA) by linearly scaling positions down into the trained range rather than extrapolating past it [19]. **YaRN** does this with 10 times fewer tokens and 2.5 times fewer training steps than earlier methods [20].
- **FlashAttention** computes exact attention in tiles that fit in on-chip SRAM, cutting reads and writes to GPU main memory [21]; FlashAttention-2 makes memory linear instead of quadratic in sequence length [22].
- A long window is not the same as using it well: models do best when the relevant text is at the start or end of the context and worse in the middle [28].

**Why an agent needs it.** Agents read whole files and long tool outputs. "Lost in the middle" is a practical reason agents retrieve and summarise rather than paste everything.

**DS&A inside.** Tiling (blocked matrix algorithms, the same idea as cache-blocked matrix multiply); the online softmax trick of keeping a running maximum and sum *(our reading)*.

### 2.8 Mixture of experts

**The idea.** Replace one feed-forward block with many "experts" and a router that sends each token to a few of them. Shazeer et al.'s sparsely gated layer uses noisy top-k gating over up to thousands of experts [23]. Switch Transformers simplify the routing [24]. Mixtral has 8 experts per layer and routes each token to 2, so a token has access to 47B parameters but uses 13B [25].

**DS&A inside.** Top-k selection per token (a small heap or partial sort); load balancing across experts *(our reading)*.

---

## 3. Structured output and tool calling

A tool call is only useful if it parses. Constrained decoding guarantees it does by removing, at every step, every token that could not lead to valid output.

```mermaid
flowchart LR
    S[JSON Schema] --> G[Grammar: regex or CFG]
    G --> M[Automaton: FSM or pushdown]
    M --> K[Per-step token mask]
    L[Model logits] --> K
    K --> X[Sample a valid token]
    X --> M
```

### 3.1 Finite-state machines: Outlines

Willard and Louf reformulate generation as transitions between the states of a finite-state machine built from a regular expression. They precompute an index `σ : Q → P(V)` from each FSM state to the set of vocabulary tokens allowed in it, so finding the allowed tokens costs O(1) on average at generation time [29]. They extend the approach to context-free grammars [29].

**DS&A inside.** Regex to NFA to DFA (Thompson's construction and the subset construction); a hash map from DFA state to a bit set of allowed tokens.

### 3.2 Context-free grammars and pushdown automata: XGrammar, llguidance

JSON nests, and an FSM cannot count brackets. OpenAI's Structured Outputs converts the supplied JSON Schema into a context-free grammar and says "FSMs cannot generally express recursive types" [35].

- **XGrammar** executes a CFG with stack states. It splits the vocabulary into context-independent tokens, whose validity can be prechecked, and context-dependent tokens checked at run time, uses a persistent stack, and overlaps grammar work with GPU work; it reports up to 100 times speed-up over earlier solutions [30].
- **llguidance** parses with Earley's algorithm on top of a lexer built from derivatives of regular expressions, and computes the mask by walking a trie of all tokens; its README reports about 50 µs of CPU per mask for a 128k-token vocabulary on JSON-schema grammars, and says it is used by OpenAI for JSON Schema structured output and integrated into vLLM and SGLang [31]. It contrasts itself with Outlines, which precomputes masks for every automaton state at a start-up cost [31].
- SGLang adds a "compressed finite state machine" to decode several forced tokens at once [10].
- Grammar-constrained decoding also works as a general tool for structured NLP tasks without fine-tuning [32].
- JSONSchemaBench tests six constrained decoding frameworks against 10,000 real-world JSON schemas [33]. The current JSON Schema specification is 2020-12, split into Core and Validation documents [34].

**Why an agent needs it.** Tool calls are JSON objects that must match a schema. Constraining output turns "usually parses" into "always parses".

**DS&A inside.** Pushdown automata (a stack), Earley parsing (a chart of item sets), tries over the vocabulary, bit sets for masks, persistent (immutable, structurally shared) stacks. A toy version over a ten-token vocabulary is a good Java exercise (see the build order).

---

## 4. Training that gives a model agentic ability

```mermaid
flowchart LR
    P[Pretraining: next token] --> I[Instruction tuning: SFT]
    I --> H[Preferences: RLHF, CAI, DPO]
    H --> V[RL with verifiable rewards]
    V --> AG[Agent trajectories and environments]
```

### 4.1 Pretraining and scaling

A model is pretrained to predict the next token on a large corpus. GPT-3 (175B parameters) showed that scale alone gives strong few-shot ability from examples in the prompt [36]. Kaplan et al. found loss falls as a power law in model size, data and compute [37]. Hoffmann et al. (Chinchilla) found models were under-trained and that size and tokens should grow together, doubling tokens for every doubling of parameters [38].

### 4.2 Instruction tuning

Fine-tuning on many tasks phrased as instructions improves zero-shot performance on unseen tasks; FLAN did this over more than 60 tasks [39].

### 4.3 Learning from preferences: RLHF, Constitutional AI, DPO

- **RLHF.** Christiano et al. trained RL agents from human comparisons of pairs of trajectory segments [40]. InstructGPT applied this to language models: supervised fine-tuning on demonstrations, then a reward model from human rankings, then RL; outputs of the 1.3B InstructGPT were preferred to those of 175B GPT-3 [41]. The RL step uses PPO, a policy-gradient method with a clipped surrogate objective allowing several epochs of minibatch updates [42].
- **Constitutional AI** replaces human labels of harm with a list of principles: the model critiques and revises its own outputs, then an AI-labelled preference model drives RL ("RL from AI Feedback") [43].
- **DPO** shows the RLHF objective can be solved with a simple classification loss on preference pairs, with no separate reward model or sampling during training [44].

### 4.4 RL with verifiable rewards, reasoning models and test-time compute

- **RLVR.** Tülu 3 names "Reinforcement Learning with Verifiable Rewards": reward the model only when an answer can be checked, for example a maths answer or a constraint [45].
- **Reasoning models.** OpenAI announced o1 on 2024-09-12 as "trained with reinforcement learning to perform complex reasoning"; it "learns to hone its chain of thought", and its performance improves with both more RL (train-time compute) and more thinking time (test-time compute) [46]. The announcement does not give the algorithm.
- **GRPO.** Introduced in DeepSeekMath, Group Relative Policy Optimisation drops PPO's critic (value model): sample a group of outputs for one prompt, and use each output's reward normalised within the group, `(rᵢ − mean(r)) / std(r)`, as its advantage [47].
- **DeepSeek-R1.** DeepSeek-R1-Zero was trained with RL using rule-based rewards only: an accuracy reward and a format reward that puts reasoning between `<think>` and `</think>` tags. The authors avoided neural reward models because of reward hacking at scale, and report an "aha moment" in which the model learned to re-evaluate its approach [48].
- **Test-time compute.** Snell et al. show that choosing how to spend inference compute per prompt can beat best-of-N by more than 4 times in efficiency, and on some problems outperform a model 14 times larger [49].

**Why an agent needs it.** Agent tasks such as "make the tests pass" have verifiable outcomes, which is exactly what RLVR rewards. This is the bridge from chat models to agents.

**DS&A inside.** Group statistics (mean and standard deviation per group); a rule-based verifier is a parser plus an equality check *(our reading)*.

### 4.5 Learning to use tools: Toolformer

Toolformer teaches a model to call APIs (calculator, question answering, search, translation, calendar) in a self-supervised way: sample candidate API calls in text, execute them, and keep only those calls that reduce the loss on the following tokens [51].

### 4.6 Training on agent trajectories and environments

- **SWE-Gym**: 2,438 real Python tasks, each with a codebase, an executable runtime, unit tests and a natural-language task; training on its agent trajectories gave up to 19% absolute gains on SWE-bench Verified and Lite [52].
- **SWE-RL**: RL on GitHub pull-request data where the reward is −1 for a badly formatted answer, otherwise a similarity score between 0 and 1 between the model's patch and the merged patch computed with Python's `difflib.SequenceMatcher` [53]. Llama3-SWE-RL-70B reaches 41.0% on SWE-bench Verified [53].
- **SWE-smith**: for any Python codebase, build an environment and synthesise hundreds to thousands of tasks that break existing tests; 50k instances from 128 repositories; a 32B model trained on them reaches 40.2% on SWE-bench Verified [54].
- **R2E-Gym**: over 8.7K procedurally curated tasks built from commits by test generation and back-translation, plus hybrid execution-based and execution-free verifiers, reaching 51% on SWE-bench Verified [55].
- **Environment scaling (AgentScaler)**: automatically builds many fully simulated tool-calling environments and fine-tunes in two phases, evaluated on tau-bench, tau2-Bench and ACEBench [56].

**DS&A inside.** SWE-RL's reward is a sequence-similarity algorithm (Ratcliff and Obershelp's, not Levenshtein's; see section 7.3). Environments are containers (section 8.1).

---

## 5. Reasoning and acting methods

```mermaid
flowchart TD
    Q[Task] --> TH[Thought]
    TH --> AC[Action: tool call or code]
    AC --> OB[Observation]
    OB --> TH
    TH --> F[Final answer]
    F -.failed.-> RF[Reflection stored in memory]
    RF -.next attempt.-> TH
```

*ReAct's loop [59], with Reflexion's retry memory [60] shown dashed.*

### 5.1 Chain of thought

Prompting with a few worked examples that show intermediate steps makes large models much better at arithmetic, commonsense and symbolic reasoning [57].

### 5.2 Self-consistency

Sample several reasoning paths and take the most common final answer, instead of one greedy path. Gains reported include +17.9% on GSM8K [58]. **DS&A:** a hash map from answer to count, then an arg-max.

### 5.3 ReAct

Interleave reasoning traces with actions, so the model can plan, call a tool (a Wikipedia API in the paper), read the result and continue [59]. ReAct beat imitation and RL methods by 34% and 10% absolute on ALFWorld and WebShop with one or two examples [59]. This loop is the skeleton of nearly every agent. **DS&A:** a loop over an append-only transcript; tool dispatch by name is a map from name to handler *(our reading)*.

### 5.4 Reflexion

After a failed attempt, the agent writes a verbal reflection and keeps it in an episodic memory buffer for the next attempt, with no weight updates; reported 91% pass@1 on HumanEval [60]. **DS&A:** a bounded buffer of reflections.

### 5.5 Tree of Thoughts

Treat intermediate "thoughts" as nodes in a tree, let the model generate and score them, and search with breadth-first or depth-first search, with backtracking [61]. On the Game of 24, GPT-4 went from 4% with chain of thought to 74% [61]. **DS&A:** BFS with a queue and a beam limit; DFS with pruning below a value threshold [61].

### 5.6 LATS and Monte Carlo tree search

LATS runs Monte Carlo tree search over agent actions, with the model as value function and self-reflection, and selects children by the UCT formula [62]. UCT comes from Kocsis and Szepesvári's bandit-based Monte Carlo planning [63]. RAP uses the model as both agent and world model inside MCTS [64]. **DS&A:** a tree with visit counts and value sums per node; selection, expansion, simulation, back-propagation.

### 5.7 Code as action: CodeAct

Instead of emitting one JSON tool call at a time, the agent writes executable Python that can call several tools, loop and branch; across 17 models this gave up to 20% higher success rates [65]. **Why it matters:** the action space becomes a programming language, so the sandbox (section 8.1) becomes essential.

### 5.8 Planning as search

ToT, LATS and RAP all recast reasoning as search over a state space [61][62][64]. For a DS&A reader, they are BFS, DFS, beam search and MCTS with a language model as the successor function and heuristic.

---

## 6. Retrieval

### 6.1 BM25 and the inverted index

**The idea.** An inverted index maps each term to the list of documents that contain it. BM25 scores a document by term frequency (with saturation), inverse document frequency and a length normalisation; its derivation is in Robertson and Zaragoza's review [66]. Lucene's `BM25Similarity` defaults to `k1 = 1.2` and `b = 0.75` at tag `releases/lucene/10.6.1` [67].

**Why an agent needs it.** Exact identifiers, error messages and file names are found best by lexical search. Coding agents grep before they embed.

**DS&A inside.** Hash map from term to posting list; sorted posting lists intersected by merge or binary search; top-k with a heap. These are catalogued in [`topics/search.md`](../../../topics/search.md).

### 6.2 Dense retrieval

Encode questions and passages with two encoders and retrieve by vector similarity. DPR beat a strong Lucene BM25 system by 9 to 19 points absolute in top-20 passage accuracy [68].

### 6.3 Approximate nearest neighbour search: HNSW, IVF, PQ

- **HNSW** is a multi-layer set of proximity graphs over nested subsets of the points; each point's top layer is drawn at random with exponentially decaying probability, search starts at the top layer and descends, and the authors note its similarity to a skip list [69]. Lucene implements it in `org.apache.lucene.util.hnsw` [70]. **DS&A:** a layered graph (adjacency lists), greedy best-first search with two heaps (candidates and results), and skip-list-style random levels.
- **IVF (inverted file)**: cluster the vectors with a coarse quantiser (k-means centroids), store each cluster's vectors in an inverted list, and at search time visit only the `nprobe` nearest clusters. The Faiss paper gives the distance count as `K + P × N / K`, minimised at `K = √(P·N)` [73]. **DS&A:** k-means, an inverted list per centroid.
- **Product quantisation (PQ)**: split each vector into sub-vectors and quantise each separately against a small codebook, so a vector becomes a few bytes and distances come from lookup tables [71]. Faiss implements IVF, PQ and HNSW, including GPU search [72][73].

### 6.4 Hybrid search and reciprocal rank fusion

Run lexical and vector search and merge the rankings. Reciprocal rank fusion scores a document as the sum over result lists of `1 / (k + rank)`; Cormack, Clarke and Büttcher fixed `k = 60` in a pilot and found it near-optimal [74]. Elasticsearch's `rank_constant` defaults to 60 [75]. **DS&A:** a hash map from document id to accumulated score, then sort.

### 6.5 Retrieval-augmented generation

RAG combines a model's parametric memory with a non-parametric one, a dense vector index of Wikipedia accessed by a neural retriever [76]. Agentic retrieval is the same idea with the model deciding when and what to search.

### 6.6 Code search: syntax trees, tree-sitter and aider's repo map

**The idea.** A coding agent cannot read a whole repository, so it needs a compact map of what is defined where. Tree-sitter is "a parser generator tool and an incremental parsing library" that builds a concrete syntax tree and updates it as the file is edited, and is designed to give useful results even with syntax errors [80]. Aider's repo map uses tree-sitter to find where symbols are defined and referenced; it replaced an earlier ctags-based map [77].

**Does aider's repo map use PageRank? Yes, verified in the source.** Aider's documentation only says "a graph ranking algorithm" over a graph where each file is a node [78], and its blog post does not name the algorithm [77]. The source, `aider/repomap.py` at commit `5dc9490`, does this [79]:

- builds a `networkx.MultiDiGraph` with an edge from each file that **references** an identifier to each file that **defines** it;
- weights edges: ×10 if the identifier is mentioned in the chat, ×10 for long (8+ characters) snake, kebab or camel case names, ×0.1 for names starting with `_`, ×0.1 for names defined in more than five files, ×50 if the referencing file is in the chat, and the reference count is square-rooted so frequent names do not dominate;
- runs `nx.pagerank` with a **personalisation** vector that favours files in the chat and files whose paths match mentioned identifiers (personalised PageRank);
- then **binary-searches** the number of top-ranked tags to include so the rendered map fits the token budget, which `--map-tokens` sets and which defaults to 1k tokens [78][79].

**DS&A inside.** Syntax trees; a weighted directed multigraph; PageRank by power iteration; binary search on the answer. "PageRank and random walks" is in [`topics/algorithms.md`](../../../topics/algorithms.md).

### 6.7 Language servers

The Language Server Protocol lets one server give any editor language features. It uses JSON-RPC 2.0 messages framed by a `Content-Length` header; methods include `textDocument/references`, `workspace/symbol` and the `textDocument/publishDiagnostics` notification; positions are zero-based line and character offsets, with UTF-16 as the default encoding [81]. The Model Context Protocol says it takes inspiration from LSP and also uses JSON-RPC 2.0 [82].

**Why an agent needs it.** An LSP server gives precise "where is this defined, who calls it, what errors are there" answers that grep cannot.

**DS&A inside.** Message framing (a length-prefixed stream parser); position conversion between UTF-16 offsets and Java `String` indices (Java strings are UTF-16, which makes this direct) *(our reading)*.

---

## 7. Program analysis and software engineering inside coding agents

### 7.1 Diffs and patch formats

- **Unified diff**: two header lines (`---` and `+++`), hunks headed `@@ from-file-line-numbers to-file-line-numbers @@`, and lines prefixed by a space (context), `-` (removed) or `+` (added) [83]. Computing a diff is a shortest-edit-script problem; Myers' algorithm solves it in O(ND) time, where D is the size of the difference [84].
- **Agent edit formats**: aider offers `whole` (return the whole file), `diff` (search/replace blocks), `diff-fenced`, `udiff` (a simplified unified diff), and editor variants [85]. SWE-agent's custom agent-computer interface includes file editing, navigation and test execution designed for models [87].

**Why an agent needs it.** Rewriting whole files wastes tokens and invites accidental changes. A search/replace edit is small, but the search text must be found in the file.

### 7.2 Static analysis and test execution

SWE-agent runs a linter inside its edit command and shows selected errors to the agent [87]; its appendix lists the `flake8` selection it uses (`F821,F822,F831,E111,E112,E113,E999,E902`) [87]. Agentless shows a fixed three-phase pipeline (localisation, repair, patch validation) without letting the model choose actions, and reached 32.00% on SWE-bench Lite at $0.70 per issue [88]. Training environments such as SWE-Gym and SWE-smith are defined by executable tests [52][54].

**DS&A inside.** Syntax trees and symbol tables (the linter); test selection as a graph problem *(our reading)*.

### 7.3 Fuzzy matching and edit distance

When the model's search text is slightly wrong (whitespace, an elided line), the tool must decide whether to apply the edit.

- Aider's `replace_most_similar_chunk` at commit `5dc9490` tries an exact match, then a match ignoring leading whitespace, then a version without a spurious leading blank line, then handling `...` elisions [86]. A fuzzy fallback, `replace_closest_edit_distance` using `difflib.SequenceMatcher` with a 0.8 similarity threshold, is present but placed **after a `return` statement, so it never runs** at that commit [86].
- SWE-RL uses `difflib.SequenceMatcher` as its reward [53]. That algorithm is Ratcliff and Obershelp's matching-blocks ratio, cited as such in SWE-RL [53]; it is not Levenshtein distance.
- Classic edit distance is the Wagner and Fischer dynamic programme [89], already in the catalogue as "Edit distance" in [`topics/algorithms.md`](../../../topics/algorithms.md).

---

## 8. Systems

### 8.1 Sandboxing

An agent that can run code needs a box it cannot climb out of.

- **Linux namespaces** wrap a global resource so processes inside see their own instance: cgroup, IPC, network, mount, PID, time, user and UTS [91]. Containers combine namespaces with cgroups.
- **seccomp** filter mode attaches a Berkeley Packet Filter program that decides each system call's fate: kill the process or thread, trap, return an error, notify a user-space supervisor, trace, log, or allow [92].
- **gVisor** is "an application kernel" in user space that intercepts system calls and acts as the guest kernel, shipped as the OCI runtime `runsc` [94].
- **Firecracker** is a minimal virtual machine monitor for serverless workloads, used in AWS Lambda and Fargate, aiming to combine the security of virtualisation with low overhead [93].

**DS&A inside.** A seccomp filter is a small decision program over the system-call number and arguments, much like a lookup table *(our reading)*.

### 8.2 Version control internals

- Git is a content-addressable key-value store. Each object's key is the SHA-1 of a header (type, a space, the size, a null byte) followed by the content [95]. A **blob** is file content with no name; a **tree** lists entries of mode, type, name and the hash of a blob or sub-tree; a **commit** points to one top-level tree and its parent commits [95]. Because every object names its children by hash, the history forms a directed acyclic graph in which equal hashes mean equal sub-trees. This structure is commonly called a Merkle DAG (that term is ours, not the Git book's).
- **Worktrees** let one repository have several working trees, each with its own `HEAD` and index while sharing branches and most refs; by default Git refuses to check out a branch already checked out in another worktree [96]. This is how several coding agents can work on separate branches of one repository at once.

**DS&A inside.** Hashing, a DAG, content addressing (the same parent-hash chain as vLLM's block hashes in section 2.4).

### 8.3 Coordinating many agents

Anthropic's research system uses an orchestrator-worker pattern: a lead agent delegates to subagents that run in parallel; it reports that multi-agent systems use about 15 times as many tokens as chats, and that its multi-agent set-up beat a single agent by 90.2% on an internal research evaluation [99]. Where agents share durable state, the classic tools apply; Raft, for example, is a consensus algorithm for managing a replicated log [97].

**DS&A inside.** Work queues, fan-out and fan-in, replicated logs; the repo's `distributed-systems` module is the place for these.

---

## 9. Evaluation and statistics

### 9.1 pass@k

Generate `n ≥ k` samples per problem (the Codex paper uses `n = 200`, `k ≤ 100`), count the `c` that pass the unit tests, and estimate

`pass@k = E[ 1 − C(n − c, k) / C(n, k) ]`

over problems [100]. This is unbiased; the naive `1 − (1 − p̂)^k` from the empirical pass@1 is biased [100]. The paper gives a numerically stable implementation that avoids large binomial coefficients [100]. **DS&A:** combinatorics; compute the ratio as a running product to avoid overflow, which is the paper's point and a good Java exercise.

### 9.2 Benchmark contamination

If test problems are in the training data, scores measure memory. Golchin and Surdeanu detect contamination by prompting a model with the start of a test instance and checking whether it completes it exactly [102]; Xu et al. survey the problem [103]. For coding agents:

- SWE-bench is 2,294 issues from 12 Python repositories [101].
- SWE-Bench+ found 32.67% of successful patches in their sample had the solution in the issue or comments and 31.08% passed because of weak tests; filtering them dropped one agent's resolution rate from 12.47% to 3.97%; over 94% of issues predate model cut-offs [104].
- "The SWE-Bench Illusion" reports models identifying the buggy file path from the issue text alone up to 76% of the time on SWE-bench Verified, against up to 53% on other repositories [105].
- LiveCodeBench avoids contamination by collecting new contest problems over time [106].

### 9.3 LLM-as-judge biases

Zheng et al. examine position, verbosity and self-enhancement biases in model judges, while finding GPT-4 agrees with human preferences over 80% of the time, about as often as humans agree with each other [107]. Wang et al. show that swapping the order of two answers can flip a judge's verdict; Vicuna-13B "beat" ChatGPT on 66 of 80 queries with ChatGPT as judge [108]. **Mitigation used in both:** evaluate both orders and aggregate [107][108].

---

## Suggested build order

Each item is small enough to build in Java in this repo, with tests, and exercises DS&A the repo already catalogues. The order runs from no dependencies to items that reuse earlier ones.

| # | Build small | What it shows | DS&A it exercises | Builds on | Source |
|---|---|---|---|---|---|
| 1 | Sampler: greedy, temperature, top-p, top-k over a fixed probability table | How a token is chosen | Sorting, prefix sums, binary search, a bounded heap | none | [6] |
| 2 | BPE tokeniser: train merges on a small text, encode and decode | Why "tokens" are not words | Hash map of pair counts, priority queue with lazy deletion, trie | none | [2][3] |
| 3 | pass@k calculator with the stable product form | Unbiased estimation | Combinatorics, numerical stability | none | [100] |
| 4 | KV-cache simulator: per-token memory, fixed-chunk versus paged allocation, fragmentation report | Why vLLM exists | Arrays, page table, free list, reference counts, copy-on-write | none | [8] |
| 5 | Prefix cache, version A: block-hash chain with an LRU free queue | vLLM's design | Hash chain, hash map plus doubly linked list (reuses W015) | 4 | [11] |
| 6 | Prefix cache, version B: radix tree with leaf-first LRU eviction and reference counts | SGLang's RadixAttention | Radix trie, LRU, DFS order | 4 | [10] |
| 7 | Grammar-constrained decoder over a toy vocabulary: regex to DFA first, then a pushdown automaton for nested JSON | Why tool calls always parse | NFA to DFA, state-to-bit-set index, stack, trie over tokens | 1 | [29][30][31] |
| 8 | ReAct loop against a scripted mock model, with two tools and a step limit | The agent loop | Loop over an append-only transcript, map from tool name to handler | 7 (optional) | [59] |
| 9 | Self-consistency and Tree of Thoughts on a toy puzzle (Game of 24) with a mock scorer | Search over reasoning | Hash map vote, BFS with a beam, DFS with pruning | 8 | [58][61] |
| 10 | MCTS with UCT on a small game, then as a planner for the mock agent | LATS | Tree with visit counts, UCT selection | 9 | [62][63] |
| 11 | BM25 over an inverted index, plus reciprocal rank fusion with a second ranker | Hybrid retrieval | Hash map, posting lists, top-k heap, score accumulation | none | [66][74] |
| 12 | HNSW, small and in memory | Vector search | Layered graph, two heaps, random levels like a skip list | 11 | [69] |
| 13 | Repo map: parse Java files (with the JDK's own compiler tree API or a hand parser), build the reference graph, personalised PageRank, binary search to a token budget | How aider picks context | Syntax tree, weighted multigraph, power iteration, binary search on the answer | 2 | [79] |
| 14 | Search/replace patcher with exact, whitespace-insensitive and edit-distance matching, and a unified-diff printer | How agents edit files | String matching, Wagner-Fischer edit distance, Myers diff | none | [84][86][89] |
| 15 | Content-addressed object store: blobs, trees, commits hashed with SHA-1 | Git's internals | Hashing, DAG | none | [95] |
| 16 | MCP server over stdio with one tool, speaking JSON-RPC 2.0 | How agents reach tools | Message framing, JSON parsing, dispatch table | 8 | [82] |

Items 4 to 6 belong naturally in `machine-learning` or `system-design`; 11 and 12 overlap the weekend `search` module's Build topics, so check [`topics/search.md`](../../../topics/search.md) and the weekend plan's "where it meets the other plan" section before building them twice.

---

## References

Papers on arXiv are cited with their first-submission year and id, checked against the arXiv API on 2026-12-18.

1. Vaswani, A. et al. (2017). *Attention Is All You Need*. arXiv:1706.03762. <https://arxiv.org/abs/1706.03762>
2. Sennrich, R., Haddow, B. and Birch, A. (2015). *Neural Machine Translation of Rare Words with Subword Units*. arXiv:1508.07909. <https://arxiv.org/abs/1508.07909>
3. Radford, A. et al. (2019). *Language Models are Unsupervised Multitask Learners*. OpenAI. <https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf>
4. Kudo, T. and Richardson, J. (2018). *SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing*. arXiv:1808.06226. <https://arxiv.org/abs/1808.06226>
5. Mikolov, T. et al. (2013). *Efficient Estimation of Word Representations in Vector Space*. arXiv:1301.3781. <https://arxiv.org/abs/1301.3781>
6. Holtzman, A. et al. (2019). *The Curious Case of Neural Text Degeneration*. arXiv:1904.09751. <https://arxiv.org/abs/1904.09751>
7. (Not used.)
8. Kwon, W. et al. (2023). *Efficient Memory Management for Large Language Model Serving with PagedAttention*. arXiv:2309.06180. <https://arxiv.org/abs/2309.06180>
9. Yu, G.-I., Jeong, J. S., Kim, G.-W., Kim, S. and Chun, B.-G. (2022). *Orca: A Distributed Serving System for Transformer-Based Generative Models*. OSDI '22, pp. 521–538. <https://www.usenix.org/conference/osdi22/presentation/yu>
10. Zheng, L. et al. (2023). *SGLang: Efficient Execution of Structured Language Model Programs*. arXiv:2312.07104. <https://arxiv.org/abs/2312.07104>
11. vLLM project. *Automatic Prefix Caching* design document, `docs/design/prefix_caching.md` at commit `9d96fcd5760a4a0074caddcc058838662ade2de9`. <https://github.com/vllm-project/vllm/blob/9d96fcd5760a4a0074caddcc058838662ade2de9/docs/design/prefix_caching.md>
12. Anthropic. *Prompt caching* (Claude API documentation), read 2026-12-18. <https://platform.claude.com/docs/en/build-with-claude/prompt-caching>
13. Leviathan, Y., Kalman, M. and Matias, Y. (2022). *Fast Inference from Transformers via Speculative Decoding*. arXiv:2211.17192. <https://arxiv.org/abs/2211.17192>
14. Chen, C. et al. (2023). *Accelerating Large Language Model Decoding with Speculative Sampling*. arXiv:2302.01318. <https://arxiv.org/abs/2302.01318>
15. Dettmers, T. et al. (2022). *LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale*. arXiv:2208.07339. <https://arxiv.org/abs/2208.07339>
16. Frantar, E. et al. (2022). *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers*. arXiv:2210.17323. <https://arxiv.org/abs/2210.17323>
17. Lin, J. et al. (2023). *AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration*. arXiv:2306.00978. <https://arxiv.org/abs/2306.00978>
18. Su, J. et al. (2021). *RoFormer: Enhanced Transformer with Rotary Position Embedding*. arXiv:2104.09864. <https://arxiv.org/abs/2104.09864>
19. Chen, S. et al. (2023). *Extending Context Window of Large Language Models via Positional Interpolation*. arXiv:2306.15595. <https://arxiv.org/abs/2306.15595>
20. Peng, B. et al. (2023). *YaRN: Efficient Context Window Extension of Large Language Models*. arXiv:2309.00071. <https://arxiv.org/abs/2309.00071>
21. Dao, T. et al. (2022). *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness*. arXiv:2205.14135. <https://arxiv.org/abs/2205.14135>
22. Dao, T. (2023). *FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning*. arXiv:2307.08691. <https://arxiv.org/abs/2307.08691>
23. Shazeer, N. et al. (2017). *Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer*. arXiv:1701.06538. <https://arxiv.org/abs/1701.06538>
24. Fedus, W., Zoph, B. and Shazeer, N. (2021). *Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity*. arXiv:2101.03961. <https://arxiv.org/abs/2101.03961>
25. Jiang, A. Q. et al. (2024). *Mixtral of Experts*. arXiv:2401.04088. <https://arxiv.org/abs/2401.04088>
26. Shazeer, N. (2019). *Fast Transformer Decoding: One Write-Head is All You Need*. arXiv:1911.02150. <https://arxiv.org/abs/1911.02150>
27. Ainslie, J. et al. (2023). *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints*. arXiv:2305.13245. <https://arxiv.org/abs/2305.13245>
28. Liu, N. F. et al. (2023). *Lost in the Middle: How Language Models Use Long Contexts*. arXiv:2307.03172. <https://arxiv.org/abs/2307.03172>
29. Willard, B. T. and Louf, R. (2023). *Efficient Guided Generation for Large Language Models*. arXiv:2307.09702. <https://arxiv.org/abs/2307.09702>
30. Dong, Y. et al. (2024). *XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models*. arXiv:2411.15100. <https://arxiv.org/abs/2411.15100>
31. guidance-ai. *llguidance* README at commit `6eff6ccb329b41fa0482b3983e6dd22d8f964a38`. <https://github.com/guidance-ai/llguidance/blob/6eff6ccb329b41fa0482b3983e6dd22d8f964a38/README.md>
32. Geng, S. et al. (2023). *Grammar-Constrained Decoding for Structured NLP Tasks without Finetuning*. arXiv:2305.13971. <https://arxiv.org/abs/2305.13971>
33. Geng, S. et al. (2025). *JSONSchemaBench: A Rigorous Benchmark of Structured Outputs for Language Models*. arXiv:2501.10868. <https://arxiv.org/abs/2501.10868>
34. JSON Schema. *Specification* (current version 2020-12), read 2026-12-18. <https://json-schema.org/specification>
35. OpenAI (2024-08-06). *Introducing Structured Outputs in the API*. <https://openai.com/index/introducing-structured-outputs-in-the-api/>
36. Brown, T. B. et al. (2020). *Language Models are Few-Shot Learners*. arXiv:2005.14165. <https://arxiv.org/abs/2005.14165>
37. Kaplan, J. et al. (2020). *Scaling Laws for Neural Language Models*. arXiv:2001.08361. <https://arxiv.org/abs/2001.08361>
38. Hoffmann, J. et al. (2022). *Training Compute-Optimal Large Language Models*. arXiv:2203.15556. <https://arxiv.org/abs/2203.15556>
39. Wei, J. et al. (2021). *Finetuned Language Models Are Zero-Shot Learners*. arXiv:2109.01652. <https://arxiv.org/abs/2109.01652>
40. Christiano, P. et al. (2017). *Deep reinforcement learning from human preferences*. arXiv:1706.03741. <https://arxiv.org/abs/1706.03741>
41. Ouyang, L. et al. (2022). *Training language models to follow instructions with human feedback*. arXiv:2203.02155. <https://arxiv.org/abs/2203.02155>
42. Schulman, J. et al. (2017). *Proximal Policy Optimization Algorithms*. arXiv:1707.06347. <https://arxiv.org/abs/1707.06347>
43. Bai, Y. et al. (2022). *Constitutional AI: Harmlessness from AI Feedback*. arXiv:2212.08073. <https://arxiv.org/abs/2212.08073>
44. Rafailov, R. et al. (2023). *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*. arXiv:2305.18290. <https://arxiv.org/abs/2305.18290>
45. Lambert, N. et al. (2024). *Tulu 3: Pushing Frontiers in Open Language Model Post-Training*. arXiv:2411.15124. <https://arxiv.org/abs/2411.15124>
46. OpenAI (2024-09-12). *Learning to reason with LLMs*. <https://openai.com/index/learning-to-reason-with-llms/>
47. Shao, Z. et al. (2024). *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models*. arXiv:2402.03300. <https://arxiv.org/abs/2402.03300>
48. DeepSeek-AI (2025). *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning*. arXiv:2501.12948 (details quoted from v1). <https://arxiv.org/abs/2501.12948v1>
49. Snell, C. et al. (2024). *Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters*. arXiv:2408.03314. <https://arxiv.org/abs/2408.03314>
50. (Not used.)
51. Schick, T. et al. (2023). *Toolformer: Language Models Can Teach Themselves to Use Tools*. arXiv:2302.04761. <https://arxiv.org/abs/2302.04761>
52. Pan, J. et al. (2024). *Training Software Engineering Agents and Verifiers with SWE-Gym*. arXiv:2412.21139. <https://arxiv.org/abs/2412.21139>
53. Wei, Y. et al. (2025). *SWE-RL: Advancing LLM Reasoning via Reinforcement Learning on Open Software Evolution*. arXiv:2502.18449. <https://arxiv.org/abs/2502.18449>
54. Yang, J. et al. (2025). *SWE-smith: Scaling Data for Software Engineering Agents*. arXiv:2504.21798. <https://arxiv.org/abs/2504.21798>
55. Jain, N. et al. (2025). *R2E-Gym: Procedural Environments and Hybrid Verifiers for Scaling Open-Weights SWE Agents*. arXiv:2504.07164. <https://arxiv.org/abs/2504.07164>
56. Fang, R. et al. (2025). *Towards General Agentic Intelligence via Environment Scaling*. arXiv:2509.13311. <https://arxiv.org/abs/2509.13311>
57. Wei, J. et al. (2022). *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*. arXiv:2201.11903. <https://arxiv.org/abs/2201.11903>
58. Wang, X. et al. (2022). *Self-Consistency Improves Chain of Thought Reasoning in Language Models*. arXiv:2203.11171. <https://arxiv.org/abs/2203.11171>
59. Yao, S. et al. (2022). *ReAct: Synergizing Reasoning and Acting in Language Models*. arXiv:2210.03629. <https://arxiv.org/abs/2210.03629>
60. Shinn, N. et al. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning*. arXiv:2303.11366. <https://arxiv.org/abs/2303.11366>
61. Yao, S. et al. (2023). *Tree of Thoughts: Deliberate Problem Solving with Large Language Models*. arXiv:2305.10601. <https://arxiv.org/abs/2305.10601>
62. Zhou, A. et al. (2023). *Language Agent Tree Search Unifies Reasoning Acting and Planning in Language Models*. arXiv:2310.04406. <https://arxiv.org/abs/2310.04406>
63. Kocsis, L. and Szepesvári, C. (2006). *Bandit Based Monte-Carlo Planning*. ECML 2006, LNCS. doi:10.1007/11871842_29. <https://doi.org/10.1007/11871842_29>
64. Hao, S. et al. (2023). *Reasoning with Language Model is Planning with World Model*. arXiv:2305.14992. <https://arxiv.org/abs/2305.14992>
65. Wang, X. et al. (2024). *Executable Code Actions Elicit Better LLM Agents*. arXiv:2402.01030. <https://arxiv.org/abs/2402.01030>
66. Robertson, S. and Zaragoza, H. (2009). *The Probabilistic Relevance Framework: BM25 and Beyond*. Foundations and Trends in Information Retrieval. doi:10.1561/1500000019. <https://doi.org/10.1561/1500000019>
67. Apache Lucene. `BM25Similarity.java` at tag `releases/lucene/10.6.1`. <https://github.com/apache/lucene/blob/releases/lucene/10.6.1/lucene/core/src/java/org/apache/lucene/search/similarities/BM25Similarity.java>
68. Karpukhin, V. et al. (2020). *Dense Passage Retrieval for Open-Domain Question Answering*. arXiv:2004.04906. <https://arxiv.org/abs/2004.04906>
69. Malkov, Yu. A. and Yashunin, D. A. (2016). *Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs*. arXiv:1603.09320. <https://arxiv.org/abs/1603.09320>
70. Apache Lucene. `HnswGraph.java` at tag `releases/lucene/10.6.1`. <https://github.com/apache/lucene/blob/releases/lucene/10.6.1/lucene/core/src/java/org/apache/lucene/util/hnsw/HnswGraph.java>
71. Jégou, H., Douze, M. and Schmid, C. (2011). *Product Quantization for Nearest Neighbor Search*. IEEE TPAMI. doi:10.1109/TPAMI.2010.57. <https://doi.org/10.1109/TPAMI.2010.57>
72. Johnson, J., Douze, M. and Jégou, H. (2017). *Billion-scale similarity search with GPUs*. arXiv:1702.08734. <https://arxiv.org/abs/1702.08734>
73. Douze, M. et al. (2024). *The Faiss library*. arXiv:2401.08281. <https://arxiv.org/abs/2401.08281>
74. Cormack, G. V., Clarke, C. L. A. and Büttcher, S. (2009). *Reciprocal rank fusion outperforms Condorcet and individual rank learning methods*. SIGIR '09. doi:10.1145/1571941.1572114. <https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf>
75. Elastic. *Reciprocal rank fusion* (Elasticsearch reference, `main` branch source), read 2026-12-18. <https://github.com/elastic/elasticsearch/blob/main/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion.md>
76. Lewis, P. et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. arXiv:2005.11401. <https://arxiv.org/abs/2005.11401>
77. Aider (2023-10-22). *Building a better repository map with tree sitter*. <https://aider.chat/2023/10/22/repomap.html>
78. Aider. *Repository map* documentation, read 2026-12-18. <https://aider.chat/docs/repomap.html>
79. Aider. `aider/repomap.py` at commit `5dc9490bb35f9729ef2c95d00a19ccd30c26339c`. <https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/repomap.py>
80. Tree-sitter documentation, read 2026-12-18. <https://tree-sitter.github.io/tree-sitter/>
81. Microsoft. *Language Server Protocol Specification 3.17*. <https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/>
82. Model Context Protocol. *Specification* (version 2026-07-28 shown as latest on 2026-12-18). <https://modelcontextprotocol.io/specification/latest>
83. GNU diffutils manual. *Detailed Description of Unified Format*. <https://www.gnu.org/software/diffutils/manual/html_node/Detailed-Unified.html>
84. Myers, E. W. (1986). *An O(ND) difference algorithm and its variations*. Algorithmica 1. doi:10.1007/BF01840446. <https://doi.org/10.1007/BF01840446>
85. Aider. *Edit formats* documentation, read 2026-12-18. <https://aider.chat/docs/more/edit-formats.html>
86. Aider. `aider/coders/editblock_coder.py` at commit `5dc9490bb35f9729ef2c95d00a19ccd30c26339c`. <https://github.com/Aider-AI/aider/blob/5dc9490bb35f9729ef2c95d00a19ccd30c26339c/aider/coders/editblock_coder.py>
87. Yang, J. et al. (2024). *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*. arXiv:2405.15793. <https://arxiv.org/abs/2405.15793>
88. Xia, C. S. et al. (2024). *Agentless: Demystifying LLM-based Software Engineering Agents*. arXiv:2407.01489. <https://arxiv.org/abs/2407.01489>
89. Wagner, R. A. and Fischer, M. J. (1974). *The String-to-String Correction Problem*. Journal of the ACM 21(1). doi:10.1145/321796.321811. <https://doi.org/10.1145/321796.321811>
90. (Not used.)
91. Linux man-pages. *namespaces(7)*. <https://man7.org/linux/man-pages/man7/namespaces.7.html>
92. Linux man-pages. *seccomp(2)*. <https://man7.org/linux/man-pages/man2/seccomp.2.html>
93. Agache, A. et al. (2020). *Firecracker: Lightweight Virtualization for Serverless Applications*. NSDI '20, pp. 419–434. <https://www.usenix.org/conference/nsdi20/presentation/agache>
94. gVisor documentation, read 2026-12-18. <https://gvisor.dev/docs/>
95. Chacon, S. and Straub, B. *Pro Git*, 2nd ed., "Git Internals: Git Objects". <https://git-scm.com/book/en/v2/Git-Internals-Git-Objects>
96. Git. *git-worktree* documentation. <https://git-scm.com/docs/git-worktree>
97. Ongaro, D. and Ousterhout, J. (2014). *In Search of an Understandable Consensus Algorithm*. USENIX ATC '14, pp. 305–319. <https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro>
98. (Not used.)
99. Anthropic (2025-06-13). *How we built our multi-agent research system*. <https://www.anthropic.com/engineering/multi-agent-research-system>
100. Chen, M. et al. (2021). *Evaluating Large Language Models Trained on Code*. arXiv:2107.03374. <https://arxiv.org/abs/2107.03374>
101. Jimenez, C. E. et al. (2023). *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* arXiv:2310.06770. <https://arxiv.org/abs/2310.06770>
102. Golchin, S. and Surdeanu, M. (2023). *Time Travel in LLMs: Tracing Data Contamination in Large Language Models*. arXiv:2308.08493. <https://arxiv.org/abs/2308.08493>
103. Xu, C. et al. (2024). *Benchmark Data Contamination of Large Language Models: A Survey*. arXiv:2406.04244. <https://arxiv.org/abs/2406.04244>
104. Aleithan, R. et al. (2024). *SWE-Bench+: Enhanced Coding Benchmark for LLMs*. arXiv:2410.06992. <https://arxiv.org/abs/2410.06992>
105. Liang, S., Garg, S. and Zilouchian Moghaddam, R. (2025). *The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason*. arXiv:2506.12286. <https://arxiv.org/abs/2506.12286>
106. Jain, N. et al. (2024). *LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code*. arXiv:2403.07974. <https://arxiv.org/abs/2403.07974>
107. Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*. arXiv:2306.05685. <https://arxiv.org/abs/2306.05685>
108. Wang, P. et al. (2023). *Large Language Models are not Fair Evaluators*. arXiv:2305.17926. <https://arxiv.org/abs/2305.17926>

---

## Loose ends

Items not verified, or verified only in part, or in conflict. None of them is stated as fact above.

1. **Aider's PageRank and fuzzy matching are read from one commit on `main` (`5dc9490`), not a release tag.** The latest tagged release seen was v0.86.0 (2025-08-09); the release tag itself was not read. The documentation says only "a graph ranking algorithm"; the source says `nx.pagerank`. The disabled fuzzy-match fallback (code after `return`) may be deliberate or a leftover; the commit history was not checked.
2. **Orca**: only the abstract was read. Details of selective batching beyond "applies batching only to a selected set of operations" are not covered. The name "continuous batching" is not Orca's term; its first use was not traced.
3. **Firecracker**: only the abstract page was read. Boot time, memory overhead and density figures from the paper were not checked and are not quoted.
4. **MCP specification**: the site showed version 2026-07-28 as latest, with a `server/discover` call and "stateless, self-contained requests". These look like changes from the 2025 versions and were not cross-checked against the schema or changelog. Re-check before writing the MCP server build item.
5. **Anthropic prompt-caching numbers** (minimum lengths, multipliers) are model-specific and change. They are correct for 2026-12-18 only; the second half of that page was not read.
6. **Self-reported performance**: vLLM's 2 to 4 times, SGLang's 6.4 times, XGrammar's 100 times, llguidance's 50 µs and the SWE-bench scores in section 4.6 are the authors' own claims, not reproduced. SWE-bench scores across papers use different scaffolds and are not comparable with each other.
7. **"Merkle DAG"** is a common name for Git's object graph but is not used in the Git book; it is this document's label. Git's SHA-256 object format was not checked.
8. **The heap in beam search, the trie in BPE encoding, the online softmax in FlashAttention** and the other *(our reading)* notes are implementation suggestions, not claims from the papers.
9. **OpenAI o1**: the announcement gives no training algorithm. Nothing here says how o1 was trained beyond "reinforcement learning" and "chain of thought".
10. **DeepSeek-R1**: the arXiv v2 abstract (matching the later journal version) is worded differently from v1. The reward and `<think>` tag details are quoted from the v1 PDF and were not re-checked against v2.
11. **RLVR origin**: Tülu 3 names the method; earlier work used verifiable rewards under other names. Who used the idea first was not traced.
12. **Contamination of SWE-bench Verified**: the SWE-Bench Illusion paper's evidence is consistent with memorisation but does not prove it; SWE-Bench+ studied one agent and model at one point in time.
13. **OpenSearch's RRF default constant** was not checked; only Elasticsearch's (60) and the paper's (60).
14. **Lucene HNSW**: only the existence of `HnswGraph.java` at `releases/lucene/10.6.1` was checked, not its implementation. The weekend `search` module will cover that.
15. **Not covered, worth a later pass**: multi-head latent attention (DeepSeek-V2/V3), draft-head speculative methods (Medusa, EAGLE), ring and sequence-parallel attention, process reward models (Lightman et al., arXiv:2305.20050, abstract read but not used), MetaGPT and OpenHands (ids verified, content not read), and the tool-use wire formats of the Anthropic and OpenAI APIs.
16. **Reference numbers 7, 50, 90 and 98 are unused** placeholders left so the numbering stays stable if those sources are added back.
