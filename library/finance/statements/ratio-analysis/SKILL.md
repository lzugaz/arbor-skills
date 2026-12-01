---
name: ratio-analysis
description: Compute and interpret financial ratios (liquidity, leverage, profitability, efficiency, returns) from financial statements, with correct formulas, consistent periods, and plain-language interpretation. Use when the user asks for ratios, financial health checks, or comparisons of companies' fundamentals.
---

# Financial ratio analysis

Ratios are easy to compute and easy to get subtly wrong: mixing a year-end balance with a full-year flow, using net debt in one place and gross debt in another, or comparing a bank's ratios to a retailer's. The value you add is getting the definitions consistent and explaining what the numbers mean for *this* business.

## Formulas (state which you used)

| Group | Ratio | Formula |
|---|---|---|
| Liquidity | Current ratio | Current assets / current liabilities |
| | Quick ratio | (Cash + ST investments + receivables) / current liabilities |
| Leverage | Debt / equity | Total debt / total shareholders' equity |
| | Net debt / EBITDA | (Total debt − cash & ST investments) / EBITDA |
| | Interest coverage | EBIT / interest expense |
| Profitability | Gross, operating, net margin | Each profit line / revenue |
| Efficiency | Days sales outstanding | Average receivables / revenue × 365 |
| | Inventory turnover | COGS / average inventory |
| Returns | ROE | Net income / average equity |
| | ROIC | NOPAT / average (debt + equity − cash), with NOPAT = EBIT × (1 − tax rate) |

When a ratio divides a flow (income, revenue) by a balance (assets, equity, receivables), use the average of the opening and closing balance if both are available, and say so. If only one balance is available, use it and note that.

## Interpretation

- Compare against the company's own history first, then peers in the same industry. There's no universal "good" current ratio; a grocer at 0.8 can be fine and a software company at 0.8 can be in trouble.
- Flag ratios that are distorted: negative equity makes D/E and ROE meaningless; tiny interest expense makes coverage look absurd; one-off gains inflate margins.
- For banks and insurers, say that standard industrial ratios don't apply well and use sector measures (net interest margin, CET1, combined ratio) if the data allows.

## Output

A table with ratio, value, formula inputs, and a one-phrase read ("comfortable", "stretched", "improving"), followed by 3–5 sentences on the overall picture. Show inputs so every number can be checked.
