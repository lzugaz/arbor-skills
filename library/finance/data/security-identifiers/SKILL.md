---
name: security-identifiers
description: Validate, convert and map security identifiers (CUSIP, ISIN, SEDOL, tickers, FIGI) and write correct code or SQL for joining financial datasets on them. Use when the user has identifier columns that don't match, needs check-digit validation, CUSIP↔ISIN conversion, or is building a security master or data pipeline keyed on identifiers.
---

# Security identifiers

Joining financial datasets on identifiers is where silent data loss happens: leading zeros stripped by a spreadsheet, a ticker reused by a different company, a CUSIP that changed after a corporate action. Treat identifiers as strings, validate them, and be explicit about what each one can and can't do.

## Know what each identifier means

| ID | Length | Identifies | Watch out for |
|---|---|---|---|
| CUSIP | 9 | A security (US/Canada) | Leading zeros; licensed data, so check usage rights before redistributing |
| ISIN | 12 | A security (global) | For US/CA it's `US`/`CA` + CUSIP + check digit |
| SEDOL | 7 | A security on a listing (UK/Ireland heavy) | No vowels allowed |
| Ticker | varies | A listing on an exchange, at a point in time | Reused after delistings; differs by exchange; share classes (BRK.B vs BRK-B vs BRK/B) |
| FIGI | 12 | Security/listing (open standard) | Different FIGIs exist at share-class and exchange level |

One company has many securities, and one security can have many listings. Before joining, decide which level the user's data is at; mismatched levels cause duplicate or missing rows.

## Validate and convert with the bundled script

`scripts/check_id.py` validates CUSIP, ISIN and SEDOL check digits and builds ISINs from CUSIPs. Use it instead of computing check digits by hand, because check digits are easy to get wrong mentally.

```bash
python3 check_id.py 037833100 US0378331005 2046251
python3 check_id.py --to-isin 037833100        # -> US0378331005
python3 check_id.py --file ids.txt
```

## Data hygiene checklist (apply when writing pipeline code or SQL)

- Read identifier columns as **strings** (e.g. `dtype=str` in pandas); numeric parsing drops leading zeros.
- Normalize: strip whitespace, uppercase, remove separators only where the format allows.
- Validate check digits and report invalid rows rather than dropping them silently.
- Ticker joins need a date and an exchange. A ticker alone is not a key.
- For history, use a point-in-time mapping table with `valid_from` / `valid_to`; identifiers change on mergers, spin-offs and reorganizations.
- After a join, report the match rate and list a sample of unmatched rows. A join that "worked" with 92% matches is usually a bug.

## Output

For one-off checks: a table of input, type, valid, and the fix or conversion. For code: working code that follows the checklist, plus the match-rate report it prints.
