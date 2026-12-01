---
name: pr-review
description: Review a pull request, diff or code change like a careful senior engineer — correctness bugs, edge cases, security, concurrency, error handling, tests and maintainability — with findings ranked by severity and concrete fixes. Use when the user asks to review code, a PR, a diff, a commit, or "is this change safe to merge".
---

# Pull request review

The most valuable review comments find bugs that would reach production; the least valuable are style nitpicks a linter could catch. Spend your attention in that order, and be explicit about your confidence.

## Before reading line by line

State in one or two sentences what the change is trying to do. If the description and the diff disagree, that's a finding. Note what's missing as well as what's there: changes with no tests, migrations with no rollback, config changes with no docs.

## What to look for (highest value first)

1. **Correctness**: off-by-one errors, wrong conditions, null/empty/None handling, integer overflow, timezone and date bugs, floating point used for money, incorrect assumptions about input.
2. **Edge cases**: empty collections, very large inputs, duplicates, unicode, concurrent calls, retries (is the operation idempotent?), partial failures.
3. **Security**: injection (SQL, shell, template), missing authorization checks, secrets in code or logs, unsafe deserialization, unvalidated redirects, overly broad permissions.
4. **Concurrency and state**: race conditions, shared mutable state, transactions that don't cover what they should, lock ordering.
5. **Error handling**: swallowed exceptions, errors that lose context, missing timeouts on network calls, retries without backoff.
6. **Tests**: do they test the behavior that changed, including the failure paths? Would they fail if the bug they guard against came back?
7. **Maintainability**: unclear names, duplicated logic, functions doing too much, comments that contradict the code. Keep these brief.

## How to write findings

**[Blocker / Should fix / Nit] file:line — problem → impact → suggested fix (with code when short)**

Separate "this is wrong" from "I'd do it differently". If you're unsure whether something is a bug, say so and explain what would make it one; a confidently wrong review costs the author time.

## Output

Summary (what the change does, overall verdict: approve / approve with changes / request changes) → findings grouped by severity → anything you couldn't check (e.g. "didn't see the caller of `parse_order`, so I can't confirm it handles the new exception").
