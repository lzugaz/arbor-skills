---
name: lbo-model
description: Build or sanity-check a leveraged buyout (LBO) model — sources and uses, debt schedule, cash sweep, exit, and IRR/MOIC with returns attribution — keeping the math consistent and assumptions explicit. Use when the user mentions an LBO, private equity returns, a buyout case, paper LBO, or IRR from a leveraged acquisition.
---

# LBO model

An LBO answers one question: if a sponsor buys this business with mostly debt, what return do they earn? Most errors come from sources and uses that don't balance, interest calculated on the wrong debt balance, and IRR computed on the wrong cash flows. Build it so each of those can be checked at a glance.

## Build

1. **Entry**: purchase enterprise value = entry multiple × LTM EBITDA. Add fees and minimum cash to get total uses.
2. **Sources and uses**: debt tranches (e.g. senior at 4.0x EBITDA, sub at 1.5x) with rates, plus sponsor equity as the plug. Sources must equal uses; show the check.
3. **Operating projection** (usually 5 years): revenue growth, EBITDA margin, D&A, capex, working capital, taxes.
4. **Debt schedule**: free cash flow after interest and mandatory amortization goes to the cash sweep, paying down the most senior prepayable debt first. Compute interest on the **beginning-of-year** balance (or the average balance, with a note on the circularity it creates) and say which.
5. **Exit**: exit EV = exit multiple × final-year EBITDA (default to the entry multiple, so you don't bake in multiple expansion); equity at exit = exit EV − net debt.
6. **Returns**: MOIC = exit equity / sponsor equity; IRR from the dated equity cash flows (negative at entry, positive at exit, plus any dividends). For a quick check, IRR ≈ MOIC^(1/years) − 1 with no interim cash flows.
7. **Returns attribution**: split the value created into EBITDA growth, multiple change, and debt paydown. This shows whether the deal works because of the business or because of the financing.

## Sanity checks

- Leverage at entry versus market norms for the sector; interest coverage (EBITDA / interest) above about 2x in year 1.
- Debt should not go negative; stop the sweep at zero.
- The base case should not depend on multiple expansion; show a case with a lower exit multiple.

## Output

Sources & uses table → projection and debt schedule → exit and returns (IRR, MOIC) → returns attribution → sensitivity of IRR to entry/exit multiple and leverage. If building in code or a sheet, keep inputs separate from calculations. Illustrative only, not investment advice.
