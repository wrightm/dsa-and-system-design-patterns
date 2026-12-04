# Notes: Dynamic array

Raw working notes for the article in this folder. Not published. Questions are logged as they are asked, with the answer that resolved them, so the article can draw on real confusions.

## Questions

<!-- Format:
### YYYY-MM-DD: the question, in the words it was asked
What resolved it. Link to code, a test, or a source file if that is what made it click.
-->

### 2026-12-02: I would like to go over the overall plan there and what we will do over the three tasks make sure we are covering what I expect.

Asked before starting L001. Claude laid out the three sittings as the weekday plan had them (L001 the grow-by-one version with a test counting copies; L002 doubling, insert and remove with shifting, bounds checks, unit and property tests against `ArrayList`; L003 the recorded append-with-resize scenario, `ArrayList.grow` read at a pinned JDK tag, and the article), and then listed seven things the items did not mention:

1. amortised analysis (the catalogue lists it as needed and no article on it exists);
2. why `ArrayList` grows by half and not by doubling;
3. shrinking, and the thrashing when the shrink point sits at the growth point;
4. a JMH run;
5. the iterator and `modCount`;
6. the generic array (`new E[n]` is not allowed, and the unchecked cast fails this build unless handled);
7. clearing the slot on remove so the old object can be collected.

His answer: "1, 2, 3, 6 and 7." The three plan items were reworded the same day to carry them. The iterator stays out (it is its own catalogue topic in foundations).

### 2026-12-02: What about anything on mechanical sympathy when comparing arryalist such as [a pasted table of fastutil, Eclipse Collections, Agrona, HPPC and Brownies Collections] any core java principles which could come up on jane street or other high frequency trading interviews ? not sure we want to cover concurrency right now or do that in another article

The pasted table gave, for each library, what it is best for, its list classes and its trade-offs (for example fastutil: speed and memory for primitives, `IntArrayList`, a large JAR). Where the table came from is not recorded and none of it has been checked.

Claude's answer:

- Yes to mechanical sympathy, because it is the honest end of this topic: an `ArrayList<Integer>` is an array of references to boxed objects, not an array of numbers, and every library in the table exists to remove that. The way to cover it here is to build it, not to survey libraries: a primitive `int` version of his own array, compared with the generic one. Any speed or memory figure needs a JMH run or a measured object layout, so item 4 above comes back in if he wants this.
- The libraries get a short "in the wild" paragraph at most, each claim checked against the library's own source or documentation at a pinned version first.
- What a low-latency Java interview draws from this structure: amortised O(1) is an average and the resize is a latency spike, so pre-size; boxing and what it costs in memory and cache misses; allocation on the hot path and the garbage it makes; `System.arraycopy`; the growth factor and reuse of freed memory; bounds checks and what the JIT removes; very large arrays and the collector. Claude also said Jane Street works mostly in OCaml, so their questions are less likely to be about the JVM than those of a Java trading firm; that is from Claude's memory, not checked.
- Concurrency: another article. This one says the structure is not thread-safe and stops there. `CopyOnWriteArrayList` is already a catalogue entry of its own.

Claude proposed a fourth sitting for the primitive version and its measurements. His answer, the same day: "yes add fourth sitting". It is L004 in the weekday plan; the later learning items each moved up by one number (the open-addressing hash set is now L005 to L007), and stage A is 61 items.

### 2026-12-02: I have added methods to GrowByOneArray do I just need to write tests now?

Not quite. Claude read the class and compiled it. Three things come before the tests:

- It does not compile in this build. The field is `T[]` and both allocations are `(T[]) new Object[n]`, which is an unchecked cast; the build treats warnings as errors. The cast only appears to work because generics are erased: at run time the array is an `Object[]` whatever `T` is. The two ways out are to keep the field as `Object[]` and cast one element in `get`, which is what `ArrayList` does with `elementData`, or to keep `T[]` and suppress the warning with a reason. Either way a `@SuppressWarnings("unchecked")` is needed somewhere, on the smallest scope that works.
- Nothing counts the copies, and the test for this sitting is a count of copies. The class needs a counter that the copy loop increments and a way to read it.
- The constructor takes a size and allocates that many slots, so `new GrowByOneArray<>(3)` reports a size of 3 and holds three nulls before anything is added. In this version the array is always exactly full, so the length is the size; a starting size other than 0 breaks that.

The `add`, `get` with its bounds check, and `size` are otherwise right.

### 2026-12-02: can you explain type eraser and also why just putting a suppress check works. Assuming at runtime we know type T to cast?

("type eraser" is type erasure.) The assumption is the wrong way round, and that is the useful part: at run time `T` is not known. The compiler checks generics and then removes them, so `GrowByOneArray<String>` and `GrowByOneArray<Integer>` are the same class at run time, with `T` replaced by `Object`.

What Claude explained:

- A cast to `T` inside the class therefore checks nothing when it runs. It becomes a cast to `Object`, which always passes. That is what "unchecked" means: the compiler is saying it cannot insert a real check here.
- The real check is at the caller. Where the caller writes `String s = list.get(0)`, the compiler inserts a cast to `String` there, because at that point it knows the type.
- Suppressing the warning adds no safety and changes nothing in the compiled code. It is the programmer signing for what the compiler cannot verify. The claim being signed here: the array is private and the only way in is `add(T)`, so everything in it is a `T`.
- Where the claim would be false: a `T[]` field handed to the caller. With `T` as `String` the caller's inserted cast is to `String[]`, the real object is an `Object[]`, and it throws `ClassCastException` far from the line that was wrong. That is the reason to prefer an `Object[]` field with the cast on a single element in `get`.

Not backed by a test in this repo yet. Whether this resolved it is not recorded yet.

### 2026-12-02: I have updated GrowByOneArray can you check it what are the other asks

The file on disk was the same as before, character for character: `T[]` field, two unchecked casts, the constructor taking a size, no counter. Most likely the edit was not saved in the editor. Claude said so and restated the three asks (the unchecked cast, a copy counter, the constructor's size) and the five tests.

### 2026-12-02: how about now

The saved class compiles: `Object[]` field, one `(T)` cast in `get` under `@SuppressWarnings("unchecked")`, a no-argument constructor starting at length 0, and a `copyCount` with a getter. All three asks are met.

One thing to decide before the tests. `add` increments `copyCount` inside the copy loop and once more after it, for the write of the new value. So the counter is "slots written", not "elements copied": 4 appends give 10, not 6, and n appends give n(n + 1)/2, not n(n − 1)/2. Claude's view: count only the copies of existing elements. Writing the new value happens once per append in every design, including a fixed array that never grows, so it is not a cost of growing; and L002's claim "fewer than 2n copies for n appends" is about the same number. His choice is not recorded yet.

Follow-up, same day: "I have moved back to copy I will write the tests now". The second increment is gone, so `copyCount` counts copies of existing elements: 6 for 4 appends, 499,500 for 1,000.

### 2026-12-02: why I am i getting an error

The test file had been renamed to `GrowByOneArray.java` with the class `GrowByOneArray`, in the same package as the class under test. Two classes cannot share one fully qualified name, `learn.ds.dynamicarray.GrowByOneArray`. Inside the test file the name meant the test class itself, which has no type parameter, so `GrowByOneArray<Integer>` failed with "type GrowByOneArray does not take parameters" and "cannot use '<>' with non-generic class". The message says nothing about a name clash, which is why it reads as a generics problem. The fix is the usual name: `GrowByOneArrayTest` in `GrowByOneArrayTest.java`. The `@Disabled` left over from the scaffold also has to go, or the test is skipped.

### 2026-12-02: I am getting an import error with expect

`expect(x).toBe(0)` is Jest, the JavaScript test library; nothing in Java provides it, so there is no import that fixes it. This repo's tests use AssertJ, where the same line is `assertThat(x).isEqualTo(0)` with `import static org.assertj.core.api.Assertions.assertThat;`. Claude gave a table of the Jest forms beside the AssertJ ones (`toBe` and `toEqual` to `isEqualTo`, `toThrow` to `assertThatThrownBy(...).isInstanceOf(...)`). Also still in the file: the unused `Disabled` import.

### 2026-12-02: what are the tests I need to write

Asked a third time in the sitting, so the earlier table had not been enough to write from. Claude gave the five tests again, each as given, when, then: a new array (size 0, 0 copies); three values added (size 3, each read back in order); `get(-1)` and `get(size)` throw `IndexOutOfBoundsException`; 4 appends cost 6 copies, with the sum 0 + 1 + 2 + 3 written out; 1,000 appends cost 499,500, from n(n − 1)/2.

### 2026-12-02: that me finished testing

Not quite: 4 tests, 3 pass, 1 fails (module: 35 run, 1 failed). `testAddMultipleElements` adds five values and expects 6 copies; the class reports 10, which is right (0 + 1 + 2 + 3 + 4). Six is the number for four appends. The class is correct and the test's expected number is off by one append. The 1,000-append test (499,500 copies) is not written yet, and it is the one the sitting is for. L001 is not ticked.

### 2026-12-03: I have fixed the test and added the last one

The file on disk had neither change: still five appends expecting 6 copies, and no 1,000-append test. Same result as before: 4 tests, 1 failed. Second time in this topic that an edit was not on disk when checked. Claude's guess at the cause this time: `spotlessApply` had rewritten the file on disk while it was open with unsaved edits, and the editor will not save over a file that changed underneath it without asking.

### 2026-12-03: saved it now, can you check again

The fix is on disk: five appends now expect 10 copies, and all 4 tests pass (module: 35 run, 0 failed, 0 skipped). The 1,000-append test is still not in the file, so L001 is not ticked.

### 2026-12-03: added the last test, check again

He turned the five-append test into the 1,000-append one by changing the loop bound and the copy count, and left `size` expecting 5. It fails on that line (line 47): the size is 1,000. The copy count line after it was never reached, so 499,500 is not confirmed by a run yet. 4 tests, 1 failed. L001 not ticked.

### 2026-12-03: fixed it, check again

All 4 tests pass (module: 35 run, 0 failed, 0 skipped), including 1,000 appends costing 499,500 copies. L001 done. The hand-checkable small case that remains is three appends costing 3 copies; the five-append case became the 1,000-append one.

## Loose ends
- The type erasure entry describes the `ClassCastException` from handing out a `T[]` that is really an `Object[]`. No test here shows it; one small test would back the article.

- The pasted library table is unchecked: the JAR size given for fastutil, the class names, and each "best for" line. Nothing from it goes in the article until read from the library at a pinned version.
- "Jane Street works mostly in OCaml" is from Claude's memory. Check before it is said anywhere public.

<!-- Things still not understood, claims not yet verified, ideas for the article. -->
