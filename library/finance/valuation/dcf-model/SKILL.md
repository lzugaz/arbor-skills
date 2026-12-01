---
name: dcf-model
description: Build or review a discounted cash flow (DCF) valuation — free cash flow forecast, WACC, terminal value, equity bridge and sensitivity table — with every assumption explicit. Use when the user wants an intrinsic value, a price target sanity check, or asks to check someone else's DCF.
---

# DCF valuation

A DCF is mostly a machine for making assumptions visible. Most bad DCFs come from three places: a terminal value that's 85% of the answer with no one noticing, a discount rate picked to hit a target, and mixing up enterprise value and equity value. Build it so those are easy to see.

## Build

1. **Assumptions first, in one table**: revenue growth by year, operating margin path, tax rate, capex and depreciation as % of revenue, change in working capital as % of change in revenue, forecast length (usually 5–10 years). Give a one-line reason for each.
2. **Unlevered free cash flow** each year: EBIT × (1 − tax) + D&A − capex − Δ working capital.
3. **Discount rate (WACC)**: cost of equity = risk-free rate + beta × equity risk premium; after-tax cost of debt; weights at market values. State each input and where it came from. If you don't have current market inputs, say so and ask, or use clearly labeled placeholders rather than numbers from memory.
4. **Terminal value**: Gordon growth, TV = FCF(final year) × (1 + g) / (WACC − g), with g at or below long-run nominal GDP growth (roughly 2–3%). Cross-check with an exit multiple. Report terminal value as a % of enterprise value; above ~75% deserves a sentence of warning.
5. **Discounting**: use mid-year convention unless the user prefers end-of-year, and say which.
6. **Equity bridge**: enterprise value − debt − preferred − minority interest + cash = equity value; divide by **diluted** shares.
7. **Sensitivity**: a grid of value per share across WACC (±1%) and terminal growth (±0.5–1%). This is the most honest part of the output; never skip it.

## Checks before presenting

- WACC must be greater than g, or the formula breaks.
- FCF margins should converge to something plausible for the industry by the final year.
- Re-add the discounted FCFs and terminal value yourself and confirm the total.

When building in code or a spreadsheet, keep inputs separate from calculations so the user can change an assumption and see the result.

## Output

Assumptions table → FCF forecast table → WACC build → EV and equity bridge → value per share → sensitivity grid → 3–4 sentences on what drives the answer and the biggest risk to it. Note that it is an illustrative model, not investment advice.
