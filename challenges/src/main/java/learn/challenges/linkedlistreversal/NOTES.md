# Notes: Linked List Reversal

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

No questions were asked for this problem. On 2026-12-03 Michael pasted two finished versions with no message: a recursive `linked_list_reversal` and a loop, `linked_list_reversal2`. Nothing below is his question; it is a record of what was brought in.

### 2026-12-03: why StackOverflowError for java and the jvm what happens

Asked after the page said the recursive version fails on a million nodes. What Claude explained:

- Two separate areas of memory. The nodes live on the heap, which is large and shared. Each thread also has its own stack, which is small and fixed in size when the thread starts.
- Every method call puts a frame on the thread's stack (its parameters, local variables and where to return to) and takes it off when the call returns. The recursive version does not return from any call until it reaches the last node, so a list of n nodes needs n frames on the stack at the same moment.
- When a call needs a frame and there is no room left, the JVM throws `StackOverflowError` in that thread. The heap is not full and nothing is wrong with the list; the limit is the stack. The loop makes one call, so it uses one frame whatever the length.
- It is an `Error`, not an `Exception`: it can be caught, as the test does, but it is not something to recover from in real code. Here the list is also left half reversed, because the arrows are only turned on the way back up and the unwinding skips that.

Measured on 2026-12-03, on this machine (macOS, aarch64, Temurin 25.0.5, the toolchain the build uses), with a throwaway program outside the repo that searched for the longest list the recursive version could reverse on the main thread:

- default settings (`ThreadStackSize` reports 2048, in kilobytes, so 2 MB): 82,376 nodes, the same on three runs in one JVM;
- with `-Xss64m`: a million nodes reversed.

The number is for that machine, that JVM and warmed-up code. It is not a constant: the frame size changes when the JIT compiles the method, and the default stack size differs by platform.

### 2026-12-03: can you talk about the jvm memory model and what the stack and heap are and wants the difference and how does it map to the os and hardware

A follow-up to the `StackOverflowError` question. ("wants the difference" read as "what's the difference".) A naming point first: "Java Memory Model" is the name of the rules for what threads see of each other's writes; what he is asking about is the JVM's run-time memory areas.

What Claude explained, using the loop version of this problem as the example:

- The areas: one heap shared by all threads, where every object and array lives and which the garbage collector manages; one stack per thread, holding a frame per call in progress; and, outside both, class metadata and the compiled code.
- The difference, as a table: who owns it (all threads, one thread), what it holds (objects, frames with locals and references), how space is freed (the collector finds what is unreachable, the frame is popped on return), lifetime (until unreachable, until the method returns), the limit and its error (`-Xmx` and `OutOfMemoryError`, `-Xss` and `StackOverflowError`).
- The example: in the loop, `prev`, `current` and `next` are three references in one frame on the stack; the nodes they point at are on the heap. A variable never holds an object, only a primitive or a reference to one.
- The OS: the JVM is one ordinary process. The heap is a range of virtual addresses the JVM asks the OS for at start-up and fills in as needed. Each Java platform thread is an OS thread, and its stack is a block of memory the OS gives that thread, with protected pages at the end; running into them is how the overflow is detected.
- The hardware: virtual addresses are translated to physical memory a page at a time; the stack is a small, constantly reused region that stays in the CPU's cache, while objects on the heap can be anywhere, so following `next` from node to node can miss the cache at every step. That is the link to the dynamic array topic (L004): an array is one block, a linked list is scattered.

Read from this machine on 2026-12-03 (macOS, aarch64, 16 GB, Temurin 25.0.5, `-XX:+PrintFlagsFinal`): page size 16,384 bytes; `MaxHeapSize` 4 GB (a quarter of the memory); `InitialHeapSize` 256 MB; `ThreadStackSize` 2048 (KB); G1 is the collector; `UseTLAB` true; `StackYellowPages` 2 and `StackRedPages` 1.

Whether this resolved it is not recorded yet.

## Loose ends

- The page's problem, signal and solution sections are Claude's draft of 2026-12-03, in new wording with an example of its own (`3 → 8 → 5 → 2`). Michael to read it and put it in his own words.
- "What went wrong first" is empty of content: both versions arrived finished, so no wrong turn is recorded. Michael to fill in.
- The two versions were brought in as pasted. Spotless reformatted them. One change beyond that: `linked_list_reversal2` was `private` and is now `public`, so the tests can call it. It is still an instance method while `linked_list_reversal` is static, as pasted.
- `ListNode` is Claude's, written so the code compiles here: a public `val`, a public `next` and a one-argument constructor. The field names come from his code (`head.next`); `val` and the constructor are guesses at the course's class.
- The tests are Claude's: 8 cases against both versions, plus a million nodes through the loop, and a million nodes through the recursive version expecting `StackOverflowError`. That last test depends on the JVM's default thread stack size; a build run with a much larger stack would fail it.
- Whether the course's site accepted either version is not recorded. The "Solved" date is the day the tests here passed.
- Not tried: a recursive version that carries `prev` as a parameter. Java does not remove tail calls, so it would still use a frame per node; not checked here.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
- "The list is left half reversed after a `StackOverflowError`" is reasoning from the code, not a test.
- The 82,376 figure came from a throwaway program, not from a test or a JMH run in this repo, so it stays out of the page unless it is turned into one. Dividing 2 MB by it gives about 25 bytes a frame, which is a division, not a measurement of the frame.
- Not read: the JVM specification's wording on when `StackOverflowError` is thrown (section 2.5.2, from Claude's memory). Check before quoting.
- The JVM memory answer of 2026-12-03 is from Claude's memory apart from the flag values listed with it. Not checked against a source: that the heap is reserved up front and committed as needed; that an overflow is detected by touching a protected page and turned into `StackOverflowError`; that a thread gets its own allocation buffer (TLAB) so allocating is usually moving a pointer; that the JIT can keep an object that never escapes a method off the heap; that virtual threads keep their frames on the heap while not running. Check each before any of it goes in an article.
- "Following `next` can miss the cache at every step" is a claim to measure with JMH (L004 has the array side of it), not a result.
