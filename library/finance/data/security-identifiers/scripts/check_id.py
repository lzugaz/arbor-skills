#!/usr/bin/env python3
"""Validate security identifiers and convert CUSIP <-> ISIN.

Usage:
  check_id.py ID [ID ...]           # validate; type is detected from length/shape
  check_id.py --to-isin CUSIP [CC]  # build ISIN from a CUSIP (country code, default US)
  check_id.py --file ids.txt        # one identifier per line

Prints one JSON object per identifier.
"""
import json
import sys


def _char_value(c: str) -> int:
    if c.isdigit():
        return int(c)
    if c.isalpha():
        return ord(c.upper()) - 55  # A=10 .. Z=35
    return {"*": 36, "@": 37, "#": 38}.get(c, -1)


def cusip_check_digit(base8: str) -> str:
    total = 0
    for i, c in enumerate(base8.upper()):
        v = _char_value(c)
        if v < 0:
            raise ValueError(f"invalid character {c!r}")
        if i % 2 == 1:
            v *= 2
        total += v // 10 + v % 10
    return str((10 - total % 10) % 10)


def isin_check_digit(base11: str) -> str:
    digits = "".join(str(_char_value(c)) for c in base11.upper())
    total = 0
    for i, d in enumerate(reversed(digits)):
        n = int(d)
        if i % 2 == 0:  # double every other digit starting from the rightmost
            n *= 2
        total += n // 10 + n % 10
    return str((10 - total % 10) % 10)


def sedol_check_digit(base6: str) -> str:
    weights = [1, 3, 1, 7, 3, 9]
    total = 0
    for c, w in zip(base6.upper(), weights):
        if c in "AEIOU":
            raise ValueError("SEDOLs never contain vowels")
        total += _char_value(c) * w
    return str((10 - total % 10) % 10)


def validate(raw: str) -> dict:
    s = raw.strip().upper()
    out = {"input": raw.strip()}
    try:
        if len(s) == 12 and s[:2].isalpha():
            expected = isin_check_digit(s[:11])
            out.update(type="ISIN", country=s[:2], valid=s[11] == expected, expected_check_digit=expected)
            if s[:2] in ("US", "CA") and out["valid"]:
                out["cusip"] = s[2:11]
        elif len(s) == 9:
            expected = cusip_check_digit(s[:8])
            out.update(type="CUSIP", valid=s[8] == expected, expected_check_digit=expected)
        elif len(s) == 7:
            expected = sedol_check_digit(s[:6])
            out.update(type="SEDOL", valid=s[6] == expected, expected_check_digit=expected)
        elif 6 <= len(s) < 9 and s.isalnum():
            padded = s.zfill(9)
            if cusip_check_digit(padded[:8]) == padded[8]:
                out.update(type="CUSIP (leading zeros lost)", valid=False, likely_correct=padded,
                           reason="looks like a CUSIP whose leading zeros were stripped, often by a spreadsheet or numeric column")
            else:
                out.update(type="unknown", valid=False, reason="length/shape matches no ISIN (12), CUSIP (9) or SEDOL (7)")
        else:
            out.update(type="unknown", valid=False, reason="length/shape matches no ISIN (12), CUSIP (9) or SEDOL (7)")
    except ValueError as e:
        out.update(valid=False, reason=str(e))
    return out


def to_isin(cusip: str, country: str = "US") -> dict:
    v = validate(cusip)
    if v.get("type") != "CUSIP" or not v["valid"]:
        return {"input": cusip, "error": "not a valid CUSIP", "detail": v}
    base = country.upper() + cusip.upper()
    return {"input": cusip, "isin": base + isin_check_digit(base)}


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    if args[0] == "--to-isin":
        print(json.dumps(to_isin(args[1], args[2] if len(args) > 2 else "US")))
        return
    ids = args
    if args[0] == "--file":
        with open(args[1]) as f:
            ids = [line for line in f if line.strip()]
    for i in ids:
        print(json.dumps(validate(i)))


if __name__ == "__main__":
    main()
