---
name: sec-edgar
description: Pull and work with SEC EDGAR data correctly — company filings, XBRL financial facts, CIK lookups, 13F holdings and full-text search — with the required User-Agent, rate limits, CIK padding and XBRL quirks handled. Use when the user wants to fetch SEC filings or financial data programmatically, build a filings pipeline, or extract numbers from 10-K/10-Q XBRL.
---

# Working with SEC EDGAR

EDGAR is free and comprehensive, but code written from memory often fails on its rules: requests without a proper User-Agent get blocked, CIKs need zero padding, and XBRL facts come with duplicates and restatements that silently double-count. Handle these up front.

## Access rules (the SEC enforces these)

- Send a descriptive `User-Agent` header with a name and contact email, e.g. `"Jane Doe jane@example.com"`. Requests without one get 403s.
- Stay at or under **10 requests per second**; add a small sleep and retry with backoff on 429/503.
- Cache responses locally; filings don't change once filed.

## Key endpoints

| Need | Endpoint |
|---|---|
| Ticker → CIK map | `https://www.sec.gov/files/company_tickers.json` |
| A company's filing list | `https://data.sec.gov/submissions/CIK##########.json` |
| All XBRL facts for a company | `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json` |
| One concept over time | `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/Revenues.json` |
| One concept across all companies for a period | `https://data.sec.gov/api/xbrl/frames/us-gaap/Revenues/USD/CY2025.json` |
| Filing documents | `https://www.sec.gov/Archives/edgar/data/<cik>/<accession-no-dashes>/` |

`##########` is the CIK **zero-padded to 10 digits** (`320193` → `0000320193`).

## XBRL pitfalls

- **Concept names vary**: revenue may be `Revenues`, `RevenueFromContractWithCustomerExcludingAssessedTax` or `SalesRevenueNet`, depending on company and year. Check several and record which one you used.
- **Duplicates**: the same value appears in multiple filings (a 10-K repeats prior years). Deduplicate by period end and frame, and prefer the latest filing for restated numbers.
- **Duration vs. instant**: income statement items have a start and end date (duration); balance sheet items have one date (instant). Quarterly values from 10-Qs can be year-to-date, so derive Q4 as full year minus the first three quarters' YTD.
- **Units**: check `USD` vs `USD/shares`; share counts are in `shares`.

## When writing code

Wrap requests in one client that sets the User-Agent, rate-limits and caches. Read CIKs as strings. Log which concept and filing each number came from, so every figure is traceable to an accession number.

## Output

Working code (Python by default) with the client wrapper, plus a short table of what was retrieved and its source filing.
