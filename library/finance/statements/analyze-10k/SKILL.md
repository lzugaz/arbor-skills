---
name: analyze-10k
description: Analyze a company's 10-K or 10-Q (annual or quarterly SEC filing) and produce a decision-ready summary of performance, cash generation, balance sheet health, and the risks that actually changed. Use when the user shares or names a filing, asks "what's going on with this company", or wants an earnings or annual-report breakdown.
---

# Analyze a 10-K / 10-Q

A filing is long because it has to be complete, not because every part matters. Most readers want to know four things: is the business growing, is it actually generating cash, can the balance sheet take a hit, and what changed since last time. Organize everything around those questions.

## Work through the filing in this order

1. **Identify the filing**: company, form type, fiscal period, and the period you're comparing against (prior year for a 10-K, same quarter last year for a 10-Q). Comparisons to the wrong period are the most common mistake.
2. **Income statement**: revenue growth, gross margin, operating margin, and net income, each vs. the comparison period. Separate one-time items (impairments, restructuring, gains on sales) from the ongoing business and say which way they push the numbers.
3. **Cash flow**: operating cash flow vs. net income. If OCF is much lower than net income, find out why (receivables growing, inventory build, capitalized costs); that gap is often the most important finding in the whole filing. Compute free cash flow as OCF minus capex and say so.
4. **Balance sheet**: cash and short-term investments, total debt, net debt, and the debt maturity schedule if disclosed. Flag maturities in the next 24 months that exceed cash on hand.
5. **What changed**: read MD&A and the risk factors looking for *new or rewritten* items, not the boilerplate that appears every year. Also check segment results, guidance, share count changes (dilution or buybacks), and auditor or accounting-policy changes.

## Rules for numbers

- Every figure you state must come from the filing, with its period. Write "revenue $4.21B (FY2025, +8% vs FY2024)", not "revenue grew".
- Show the arithmetic for any number you computed (margins, FCF, growth rates) so the reader can check it.
- If the user only gave you part of a filing or no filing at all, say what's missing rather than filling gaps from memory; figures from memory are often stale or wrong.

## Output

```
## [Company] — [Form] for [period]
**Bottom line:** 2–3 sentences a busy person could stop at.

### Performance        (table: metric | this period | comparison | change)
### Cash               (OCF vs net income, FCF, what explains the gap)
### Balance sheet      (liquidity, leverage, near-term maturities)
### What changed       (bullets, each tied to a section of the filing)
### Questions to dig into   (2–4 items a careful analyst would follow up on)
```

End with a one-line note that this is analysis of a filing, not investment advice.
