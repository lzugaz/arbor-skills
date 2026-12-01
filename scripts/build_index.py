#!/usr/bin/env python3
"""Build index.json files for every level of the Arbor library.

Reads CATEGORY.md (categories, subcategories) and SKILL.md (skills) front
matter, plus an optional verification.json next to each SKILL.md, and writes:
  library/index.json                      -> categories
  library/<cat>/index.json                -> subcategories
  library/<cat>/<sub>/index.json          -> skills (with status)

Run after adding or editing any skill. Use --check in CI to fail if the
committed indexes are out of date.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "library"


MAX_INDEX_DESC = 300  # keep each index line short; the full description is in SKILL.md


def front_matter(path: Path) -> dict:
    text = path.read_text()
    if not text.startswith("---"):
        raise ValueError(f"{path}: missing front matter")
    block = text[text.index("\n") + 1:text.index("\n---", 3)]
    data = None
    try:
        import yaml
        data = yaml.safe_load(block)
    except Exception:  # no PyYAML, or a plain "key: value" line with a colon in the value
        data = None
    if not isinstance(data, dict):
        data = {}
        for line in block.splitlines():
            if ":" in line and not line.startswith((" ", "\t")):
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip().strip('"\'')
    return {k: (" ".join(str(v).split()) if isinstance(v, str) else v) for k, v in data.items()}


def short(desc: str) -> str:
    if len(desc) <= MAX_INDEX_DESC:
        return desc
    cut = desc[:MAX_INDEX_DESC].rsplit(" ", 1)[0]
    return cut.rstrip(",;:") + "…"


def skill_entry(d: Path) -> dict:
    fm = front_matter(d / "SKILL.md")
    entry = {"id": d.name, "description": short(fm.get("description", "")), "status": "unverified"}
    up = d / "UPSTREAM.json"
    if up.exists():
        u = json.loads(up.read_text())
        entry["source"] = f"{u['repo']} ({u['license']})"
    ver = d / "verification.json"
    if ver.exists():
        v = json.loads(ver.read_text())
        entry["status"] = v.get("status", "unverified")
        if "summary" in v:
            entry["verification"] = v["summary"]
    return entry


def build_level(d: Path) -> dict:
    fm = front_matter(d / "CATEGORY.md") if (d / "CATEGORY.md").exists() else {"title": "Arbor"}
    children, kind = [], None
    for child in sorted(p for p in d.iterdir() if p.is_dir()):
        if (child / "SKILL.md").exists():
            children.append(skill_entry(child))
            kind = kind or "skills"
        elif (child / "CATEGORY.md").exists():
            cfm = front_matter(child / "CATEGORY.md")
            children.append({"id": child.name, "description": cfm.get("description", "")})
            kind = kind or ("categories" if d == LIB else "subcategories")
    return {"title": fm.get("title", d.name), "children_kind": kind or "empty", "children": children}


def all_levels():
    yield LIB
    for p in sorted(LIB.rglob("CATEGORY.md")):
        yield p.parent


def main() -> None:
    check = "--check" in sys.argv
    stale = []
    for level in all_levels():
        out = json.dumps(build_level(level), indent=2, ensure_ascii=False) + "\n"
        target = level / "index.json"
        if check:
            if not target.exists() or target.read_text() != out:
                stale.append(str(target.relative_to(ROOT)))
        else:
            target.write_text(out)
    if check and stale:
        sys.exit("Out-of-date indexes (run scripts/build_index.py):\n  " + "\n  ".join(stale))
    print("indexes up to date" if check else "indexes written")


if __name__ == "__main__":
    main()
