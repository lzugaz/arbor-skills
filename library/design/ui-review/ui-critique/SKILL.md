---
name: ui-critique
description: Give a structured, prioritized critique of a screen, page, mockup or component — hierarchy, layout, clarity, consistency and usability — with specific fixes rather than taste-based opinions. Use when the user shares a screenshot, design, URL or UI code and asks for feedback, a review, or "how can I make this better".
---

# UI critique

Useful design feedback is specific, ranked, and tied to what the user is trying to do on the screen. "Make it cleaner" helps no one; "the primary action is the same weight as three secondary links, so make it the only filled button" does.

## First, establish the screen's job

Before critiquing, state in one sentence what the screen is for and what the user should do next (sign up, compare plans, find an order). If you can't tell, that is the first finding. Every other point is judged against this job.

## Review in this order (most to least impact)

1. **Primary action**: is it obvious within 3 seconds? Is there exactly one visually dominant action?
2. **Hierarchy**: does size, weight and color guide the eye in the order things matter? Squint at it: what stands out?
3. **Content and clarity**: are labels and headings plain and specific? Is anything ambiguous or jargon-heavy?
4. **Layout and spacing**: consistent alignment, consistent spacing scale, related items grouped, enough whitespace.
5. **Consistency**: same components look and behave the same; one style per element type.
6. **States**: empty, loading, error and success states; disabled versus hidden controls.
7. **Accessibility basics**: contrast, tap target size (about 44×44 px), not relying on color alone. For a full audit, use the accessibility-audit skill.

## How to write each finding

**[Severity] Problem → why it matters → specific fix**

Severity: **High** (blocks or misleads users), **Medium** (slows them down), **Low** (polish). Example:

> **High** — "Delete account" and "Save changes" are identical red buttons side by side → users can hit the destructive action by mistake → make Save the primary filled button and move Delete to a separate "Danger zone" section with a confirmation step.

## Output

One sentence on the screen's job, then 3 things that work well (so they don't get changed), then findings sorted by severity (usually 5–10; don't pad), then the top 3 changes you'd make first. If the user shared code, offer the changed code for the top fixes.
