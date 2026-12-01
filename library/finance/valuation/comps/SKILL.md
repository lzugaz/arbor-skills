---
name: comps
description: Run a comparable companies (trading comps) analysis — choose a defensible peer set, compute EV/Revenue, EV/EBITDA and P/E on consistent periods, and turn the multiples into an implied valuation range. Use when the user asks how a company is valued relative to peers or wants a relative valuation.
---

# Comparable companies analysis

Comps look objective but most of the judgment is hidden in two choices: which peers, and which period. Make both explicit.

## Steps

1. **Peer set**: 4–8 companies with similar business model, end markets, growth and margins. Size matters less than business model. For each, give one line on why it's included; also name one or two obvious candidates you excluded and why.
2. **Consistent inputs**:
   - Enterprise value = market cap (diluted) + debt + preferred + minority interest − cash.
   - Use the same period for everyone: last twelve months (LTM) or next fiscal year (NTM). Never mix.
   - Calendarize if fiscal years end in different months.
   - Use adjusted EBITDA consistently, and note that companies define "adjusted" differently.
3. **Multiples**: EV/Revenue, EV/EBITDA, P/E; add sector-specific ones where standard (EV/ARR for SaaS, P/B for banks). Show median and interquartile range, not just the average, since one outlier can swing an average a lot.
4. **Implied value**: apply the peer range (25th–75th percentile) to the target's metric, then bridge from EV to equity value per share.
5. **Explain the gap**: if the target trades above or below peers, give the likely reasons (growth, margins, risk, scale) rather than calling it simply cheap or expensive.

## Data honesty

Market data goes stale within days. If the user didn't supply prices and financials and you can't look them up, build the structure with clearly labeled placeholders and tell them what to fill in, instead of citing numbers from memory.

## Output

Peer rationale → comps table (company, EV, metrics, multiples) → median/IQR row → implied valuation range for the target → short interpretation. Note it's illustrative, not investment advice.
