#!/usr/bin/env python3
"""Copy third-party skills into the Arbor library, with license and provenance.

  python3 scripts/vendor.py <upstream-dir>

<upstream-dir> holds shallow clones named owner_repo (e.g. obra_superpowers),
each checked out at the commit pinned in scripts/upstream.json. For every entry
in the manifest this copies the skill folder unchanged into
library/<category>/<subcategory>/<skill-name>/, adds the upstream license (and
NOTICE when there is one) if the folder doesn't already carry one, and writes
UPSTREAM.json recording repo, path, commit and license.

Skill files are copied as-is, never edited, so each stays under its own license.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "library"
MANIFEST = json.loads((ROOT / "scripts" / "upstream.json").read_text())

MIT_TEMPLATE = """MIT License

Copyright (c) {holder}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def skill_name(skill_md: Path) -> str:
    text = skill_md.read_text()
    fm = yaml.safe_load(text[4:text.index("\n---", 4)])
    return str(fm["name"]).strip()


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    up = Path(sys.argv[1]).resolve()
    repos = MANIFEST["repos"]
    done, problems = [], []

    for sub, repo, path in MANIFEST["skills"]:
        meta = repos[repo]
        clone = up / repo.replace("/", "_")
        head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"],
                              capture_output=True, text=True).stdout.strip()
        if head != meta["commit"]:
            problems.append(f"{repo}: checkout is {head[:8] or 'missing'}, manifest pins {meta['commit'][:8]}")
            continue
        src = clone / path
        if not (src / "SKILL.md").exists():
            problems.append(f"{repo}/{path}: no SKILL.md")
            continue
        name = skill_name(src / "SKILL.md")
        dest = LIB / sub / name
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))

        if not any(p.name.lower().startswith("licen") for p in dest.iterdir()):
            if meta.get("license_file"):
                shutil.copy(clone / meta["license_file"], dest / "LICENSE")
            elif meta["license"] == "MIT" and meta.get("license_holder"):
                (dest / "LICENSE").write_text(MIT_TEMPLATE.format(holder=meta["license_holder"]))
            else:
                problems.append(f"{repo}/{path}: no license file to include")
        if meta.get("notice_file") and (clone / meta["notice_file"]).exists():
            shutil.copy(clone / meta["notice_file"], dest / "NOTICE")

        (dest / "UPSTREAM.json").write_text(json.dumps({
            "repo": repo,
            "path": path,
            "commit": meta["commit"],
            "license": meta["license"],
            "url": f"https://github.com/{repo}/tree/{meta['commit']}/{path}",
        }, indent=2) + "\n")
        done.append(f"{sub}/{name}")

    print(f"vendored {len(done)} skills")
    if problems:
        print("problems:\n  " + "\n  ".join(problems))
        sys.exit(1)


if __name__ == "__main__":
    main()
