---
name: reconciliation
description: Reconcile two financial datasets (positions, trades, cash, ledger vs bank, system A vs system B) — match records, quantify breaks, classify their causes and produce a break report. Use when the user has two sources that should agree but don't, or asks to build a recon process or script.
---

# Financial data reconciliation

A reconciliation is only useful if every difference ends up explained or assigned. The goal is not "the totals match" (offsetting errors can make totals match) but "every record either matches or is a classified break".

## Steps

1. **Define the key and the compared fields.** Key: what makes a record unique on both sides (e.g. account + security ID + date). Compared fields: quantity, amount, price, currency. Agree on tolerances up front, e.g. amounts within 0.01, prices within a rounding unit.
2. **Normalize before matching**: identifier formats (see the security-identifiers skill if relevant), dates and time zones, signs (some systems store sells as negative, some as a side flag), currencies, units (shares vs. lots, cents vs. dollars).
3. **Match in passes**, recording which pass matched each record:
   1. exact key match
   2. key match with fields within tolerance
   3. fuzzy or many-to-one matching (one trade vs. several partial fills; netted vs. gross records)
4. **Classify every break**:
   - missing on side A / missing on side B
   - quantity or amount difference
   - timing (appears on the other side a day later)
   - mapping issue (identifier or account mismatch)
   - duplicate
5. **Report**: counts and value by break type, the largest breaks first, and breaks that are aged (unresolved for more than N days), since those are the risky ones.

## When writing code

Use decimal types for money, never floats. Keep the matching logic deterministic and log each pass's results. Output a breaks file with both sides' raw values side by side, so a person can resolve breaks without re-querying either system.

## Output

A summary table (matched, breaks by type, total break value), the top breaks with likely causes, and suggested next actions. Include the code or SQL used if the user asked for a repeatable process.
