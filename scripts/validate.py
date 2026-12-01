#!/usr/bin/env python3
"""Check the Arbor library for structural problems before publishing.

Checks:
  - every folder name is lowercase letters, digits and hyphens
  - every category/subcategory has CATEGORY.md with title and description
  - every skill's SKILL.md has name == folder name and a description
  - descriptions are under 1024 characters and skills under 500 lines
  - skills sit exactly at category/subcategory/skill depth
  - every skill has at least one eval case (evals/<case>/prompt.md, case.yaml, graders/)
  - every index.json is up to date
Exits non-zero with a list of problems if anything fails.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_index import LIB, ROOT, front_matter  # noqa: E402

NAME = re.compile(r"^[a-z][a-z0-9\-]*$")


def main() -> None:
    problems = []
    skills = 0
    for d in sorted(p for p in LIB.rglob("*") if p.is_dir()):
        rel = d.relative_to(LIB)
        parts = rel.parts
        if any(x in ("evals", "scripts", "references", "assets") for x in parts):
            continue
        if any((LIB.joinpath(*parts[:i]) / "SKILL.md").exists() for i in range(1, len(parts))):
            continue  # inside a skill folder (its own resources)
        if not NAME.match(d.name):
            problems.append(f"{rel}: bad folder name")
        if (d / "SKILL.md").exists():
            skills += 1
            if len(parts) != 3:
                problems.append(f"{rel}: skill must be at category/subcategory/skill depth")
            fm = front_matter(d / "SKILL.md")
            if fm.get("name") != d.name:
                problems.append(f"{rel}: front matter name {fm.get('name')!r} != folder name")
            desc = fm.get("description", "")
            if not desc:
                problems.append(f"{rel}: missing description")
            if (d / "UPSTREAM.json").exists():
                # Third-party skill: copied unchanged, so only check provenance and license.
                up = json.loads((d / "UPSTREAM.json").read_text())
                for key in ("repo", "path", "commit", "license", "url"):
                    if not up.get(key):
                        problems.append(f"{rel}: UPSTREAM.json missing {key}")
                if not any(p.name.lower().startswith("licen") for p in d.iterdir()):
                    problems.append(f"{rel}: third-party skill without a license file")
                continue
            if len(desc) > 1024:
                problems.append(f"{rel}: description over 1024 chars")
            if len((d / "SKILL.md").read_text().splitlines()) > 500:
                problems.append(f"{rel}: SKILL.md over 500 lines")
            cases = [c for c in (d / "evals").glob("*") if c.is_dir()] if (d / "evals").exists() else []
            if not cases:
                problems.append(f"{rel}: no eval cases")
            for c in cases:
                for need in ("prompt.md", "case.yaml"):
                    if not (c / need).exists():
                        problems.append(f"{rel}/evals/{c.name}: missing {need}")
                if not list((c / "graders").glob("*.md")):
                    problems.append(f"{rel}/evals/{c.name}: no graders")
        elif (d / "CATEGORY.md").exists():
            if len(parts) > 2:
                problems.append(f"{rel}: categories only go two levels deep")
            fm = front_matter(d / "CATEGORY.md")
            if not fm.get("title") or not fm.get("description"):
                problems.append(f"{rel}: CATEGORY.md needs title and description")
        else:
            problems.append(f"{rel}: folder has neither CATEGORY.md nor SKILL.md")

    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_index.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        problems.append(r.stderr.strip() or r.stdout.strip())

    if problems:
        print("Problems found:")
        for p in problems:
            print("  -", p)
        sys.exit(1)
    print(f"OK: {skills} skills, structure and indexes valid")


if __name__ == "__main__":
    main()
