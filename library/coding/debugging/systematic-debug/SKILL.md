---
name: systematic-debug
description: Find the root cause of a bug, crash, flaky test or wrong output by reproducing it, forming and testing hypotheses, and narrowing down — instead of guessing at fixes. Use when the user reports an error, a stack trace, unexpected behavior, "it works locally but not in prod", or a test that fails intermittently.
---

# Systematic debugging

The expensive failure mode in debugging is changing things until the symptom disappears. The bug often moves somewhere else, and nobody learns why it happened. Work like a scientist: reproduce, hypothesize, test one thing at a time, and confirm the cause before fixing.

## Steps

1. **Pin down the symptom.** Exact error message and stack trace, expected vs. actual behavior, when it started, and what changed around then (deploy, dependency bump, data, config, environment). Read the whole stack trace, including the "caused by" section.
2. **Reproduce it.** Get the smallest reliable reproduction: a failing test, a script, or exact steps. If it's intermittent, look for what varies (timing, ordering, concurrency, data, time zone, environment variables) and try to force it.
3. **List hypotheses.** Write 2–4 possible causes, ranked by likelihood × how cheap they are to check. Don't commit to the first idea.
4. **Test one at a time.** Use the cheapest decisive check: add logging at the boundary, inspect actual values, check versions, bisect (`git bisect` for regressions; halve the input for data bugs). Record what each check ruled in or out.
5. **Confirm the root cause.** You should be able to explain the full chain from cause to symptom, and turning the cause on and off should turn the bug on and off.
6. **Fix and guard.** Fix the cause, not the symptom. Add a regression test that fails without the fix. Check whether the same mistake exists elsewhere in the code.

## Common culprits worth checking early

- inputs differ from what you assume (print the actual value and its type)
- environment differences: versions, config, env vars, locale, time zone, file paths
- caching or stale builds
- async ordering, race conditions, missing awaits
- off-by-one and boundary conditions
- an error swallowed upstream that surfaces later somewhere else

## Communicating

When you can't run the code yourself, give the user the exact command or log line to try next and say what each possible result would mean. That turns a back-and-forth into a narrowing search.

## Output

Root cause (one or two sentences), the evidence for it, the fix (code), the regression test, and any related places to check.
