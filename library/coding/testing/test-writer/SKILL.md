---
name: test-writer
description: Write meaningful automated tests for existing code — unit and integration tests that cover behavior, edge cases and failure paths in the project's own framework and style — and run them. Use when the user asks for tests, better coverage, regression tests for a bug, or "how do I test this".
---

# Writing tests that catch bugs

A test is worth having if it would fail when the code breaks in a way users would notice. Tests that restate the implementation, mock everything, or only check the happy path give false confidence. Aim for fewer, sharper tests.

## Before writing

1. **Match the project**: find the existing test framework, file layout, naming and fixtures (look at a neighboring test file) and follow them. A new style the team won't maintain is a net loss.
2. **List the behaviors**: from the code and any docs, write down what the unit promises: inputs → outputs, side effects, errors raised. Test those promises, not private helpers.

## What to cover, for each behavior

- the normal case
- boundaries: empty, zero, one, maximum, off-by-one edges
- invalid input and the error it should raise
- the failure paths of dependencies (timeouts, not found, permission denied)
- for bug fixes: a regression test that reproduces the bug **first** and fails before the fix

## How to write them

- One behavior per test; name it as a sentence: `test_refund_rejected_when_order_already_refunded`.
- Arrange / act / assert, with the setup visible in the test rather than hidden in distant fixtures where possible.
- Mock only at boundaries you don't own (network, clock, filesystem, third-party APIs). Mocking your own code usually tests the mock.
- Make tests deterministic: fixed seeds, frozen time, no reliance on test order or shared state.
- Assert on outcomes the user cares about, not on incidental details like log wording.

## Run them

Run the tests you wrote. If the environment allows, show they pass; for regression tests, show they fail without the fix. If a test fails because the code has a real bug, report the bug instead of weakening the test.

## Output

The test file(s), the command to run them, the results, and a short list of what's covered and what deliberately isn't (with why).
