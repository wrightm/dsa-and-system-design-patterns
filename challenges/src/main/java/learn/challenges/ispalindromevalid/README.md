---
title: "Is Palindrome Valid"
summary: ""
status: draft
date:
series:
tags: []
prerequisites: []
---

# Is Palindrome Valid

**Source:** ByteByteGo, Coding Interview Patterns, chapter "Two Pointers". Plan item W003 in [the weekday plan](../../../../../../../docs/weekday-plan.md).

**Solved:** 2026-11-19, on the course's site. The date is assigned, not recorded: Michael set the first nine problems at one a weekday up to 27 November 2026.

## The problem, in my own words

You get a string. Ignoring everything that is not a letter or a digit, say whether it reads the same forwards and backwards.

`"was it a car, or a cat i saw?"` is a palindrome. `"abc12"` is not.

Things to ask: whether upper and lower case count as the same letter, whether digits count (they do here), and whether a string with no letters or digits at all is a palindrome (it is: there is nothing to mismatch).

## The signal

A palindrome is a claim about mirrored positions: first against last, second against second-last. That is a pointer at each end. "Ignore some characters" only means a pointer sometimes steps without comparing.

## Solution

**The approach that works but costs more.** Build a cleaned copy with only letters and digits, reverse it and compare. O(n) time, but O(n) extra space, and two passes.

**Two pointers, moving inward.** `left` starts at the first character and `right` at the last. While `left < right`:

- if the character at `left` is not a letter or digit, move `left` up and look again;
- if the character at `right` is not, move `right` down and look again;
- otherwise compare the two. Different: return `false`. Same: move both inward.

If the pointers meet or cross, return `true`. A middle character in an odd-length string is never compared, which is right: it mirrors itself.

**The trap.** The skipping steps must also respect `left < right`. A string of nothing but punctuation would otherwise walk a pointer off the end.

**What stays true.** Every letter or digit outside the two pointers has been matched with its mirror.

**Cost.** O(n) time, O(1) extra space.

In an interview, ask before leaning on a library check such as `Character.isLetterOrDigit`: some interviewers want it written by hand.

**Cases the tests should cover.**

| Case | Why |
|---|---|
| empty string | true, nothing to compare |
| one character | true |
| two equal, two different | the smallest true and false |
| only punctuation and spaces | true, and the pointers must not run off the end |
| digits with separators that mirror, and that do not | digits count, separators do not |
| a sentence with punctuation that is a palindrome, and one that is not | realistic input |
| punctuation at both ends | skipping happens before the first compare |

**Code.** [`IsPalindromeValid`](IsPalindromeValid.java), with tests in [`IsPalindromeValidTest`](../../../../../test/java/learn/challenges/ispalindromevalid/IsPalindromeValidTest.java). The class is Michael's code from the course's editor, with the course's method names. It compares characters as they are, so `A` and `a` are different letters. A test records that.

## What went wrong first

Nothing that the record shows: the Submissions tab has one run, accepted, on 20 November 2026. Anything that went wrong before the first submit is not recorded.

This section was written by Claude on 2026-11-29 from the course's Submissions tab, which keeps the code of every run. The site does not show which case failed, so where a reason is given it is read from the code, not recorded. Michael to correct.

## Topics used

Two pointers (inward). No topic article yet.
