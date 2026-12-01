---
name: accessibility-audit
description: Audit a web page, component or UI code for accessibility against WCAG 2.2 AA — contrast, keyboard access, focus, semantics, labels, alt text, motion — and produce prioritized issues with code fixes. Use when the user asks about accessibility, a11y, WCAG, screen readers, contrast, or compliance of a UI.
---

# Accessibility audit (WCAG 2.2 AA)

An audit is useful when each issue names the WCAG criterion, says who it affects, and includes a concrete fix. Generic advice ("add alt text") is cheap; finding the specific failing element is the value.

## Check, in order of how often they fail in practice

1. **Text contrast** (1.4.3): 4.5:1 for normal text, 3:1 for large text (≥24px, or ≥18.66px bold). **Non-text contrast** (1.4.11): 3:1 for UI component boundaries and focus indicators. Compute ratios; don't eyeball them.
2. **Names and labels** (1.1.1, 4.1.2, 3.3.2): images have meaningful alt text (or `alt=""` if decorative); every input has a programmatic label; icon-only buttons have an accessible name.
3. **Keyboard** (2.1.1, 2.4.3, 2.4.7, 2.4.11): everything works with Tab/Enter/Space/arrows; focus order follows visual order; focus is always visible and not hidden behind sticky headers; no keyboard traps.
4. **Semantics** (1.3.1): real `<button>`, `<a>`, headings in order, lists, landmarks (`<main>`, `<nav>`). A `<div onclick>` fails keyboard and screen readers at once.
5. **Forms and errors** (3.3.1, 3.3.3): errors are announced, identify the field, and explain the fix; don't rely on color alone (1.4.1).
6. **Target size** (2.5.8): at least 24×24 CSS px.
7. **Motion and timing** (2.2.2, 2.3.3): respect `prefers-reduced-motion`; auto-playing content can be paused.
8. **ARIA**: no ARIA is better than wrong ARIA. Flag `role` misuse, `aria-hidden` on focusable elements, and redundant roles.

If you can only see a screenshot, say which checks need code or a live page (keyboard behavior, screen reader names) and audit what's visible.

## Output

A table: severity (Critical / Serious / Moderate / Minor), element, WCAG criterion, issue, who's affected, fix. Follow it with corrected code for the critical and serious issues. Note that automated and AI review catches a large share of issues but not all, and that testing with real assistive-technology users is the gold standard.
