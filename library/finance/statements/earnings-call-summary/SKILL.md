---
name: earnings-call-summary
description: Summarize an earnings call transcript or press release into what actually changed — results vs. expectations and guidance, guidance revisions, management tone shifts, and the analyst questions that got evasive answers. Use when the user shares or names an earnings call, transcript, or quarterly results release and wants the takeaways.
---

# Earnings call summary

An earnings call is mostly prepared remarks that repeat the press release. The information is in three places: what changed versus last quarter's guidance, how management's language shifted, and where analysts pushed and management dodged. Lead with those.

## Read for

1. **Results vs. guidance and expectations**: revenue, margins, EPS against the company's own prior guidance, and against consensus if the user provides it. Don't state consensus figures from memory; they change daily.
2. **Guidance changes**: raised, lowered, maintained, withdrawn, or newly introduced, with old and new ranges side by side. A "maintained" full-year guide after a strong quarter implies a weaker back half; say so.
3. **Language shifts**: compare to the prior call if available. Watch for hedges appearing ("lumpy", "elongated sales cycles", "macro uncertainty", "normalization") or disappearing, new metrics being emphasized, and old ones quietly dropped.
4. **Q&A**: which topics several analysts asked about (that's what the market cares about), and which answers were vague, redirected, or "we don't break that out". Quote short phrases only where the exact wording matters.
5. **Capital allocation**: buybacks, dividends, M&A, debt actions, headcount.

## Rules

- Separate what management said from your interpretation: "Management said X" vs. "This suggests Y".
- Every number needs its period and whether it's GAAP or adjusted.
- If you only have the press release and not the transcript, say the Q&A analysis isn't possible.

## Output

```
## [Company] Q[x] [year] — earnings takeaways
**In one line:** ...
### Results vs guidance      (table)
### Guidance changes         (old → new)
### What changed in tone     (bullets with short quotes)
### Where analysts pushed    (topic → how management answered)
### Watch next quarter       (2–3 items)
```

Note it is a summary of company communications, not investment advice.
