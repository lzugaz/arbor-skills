#!/usr/bin/env python3
"""Build docs/index.html (the GitHub Pages homepage) from the library.

Fills docs/_template.html with the live tree data (categories, subcategories,
skills, status) and the credits list, so the homepage always matches the
library. Run after build_index.py.
"""
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_index import LIB, ROOT, front_matter  # noqa: E402

AUTHORS = {
    "JuliusBrussee/caveman": "Token-saving caveman mode",
    "obra/superpowers": "Jesse Vincent's development methodology: TDD, debugging, planning",
    "anthropics/skills": "Anthropic's official skills: MCP builder, Claude API, frontend design",
    "mattpocock/skills": "Matt Pocock's engineering and productivity skills",
    "addyosmani/agent-skills": "Addy Osmani's production engineering skills",
    "vercel-labs/agent-skills": "Vercel's React and web interface guidelines",
    "trailofbits/skills": "Trail of Bits' security and modern Python/C++ skills",
    "hashicorp/agent-skills": "HashiCorp's Terraform skills",
    "jeffallan/claude-skills": "Jeff Allan's language and framework specialists",
    "wshobson/agents": "Seth Hobson's LLM-app and language pattern skills",
}


def load(rel: str) -> dict:
    return json.loads((LIB / rel / "index.json").read_text())


def main() -> None:
    data, total = [], 0
    for c in load(".")["children"]:
        cat_dir = LIB / c["id"]
        cfm = front_matter(cat_dir / "CATEGORY.md")
        subs, count = [], 0
        for s in load(c["id"])["children"]:
            sfm = front_matter(cat_dir / s["id"] / "CATEGORY.md")
            skills = [{"id": k["id"], "status": k.get("status", "unverified")}
                      for k in load(f"{c['id']}/{s['id']}")["children"]]
            count += len(skills)
            subs.append({"id": s["id"], "title": sfm["title"], "skills": skills})
        total += count
        data.append({"id": c["id"], "title": cfm["title"], "description": cfm["description"],
                     "count": count, "subs": subs})

    # Order branches so related areas sit together and finance is easy to find.
    order = ["design", "workflow", "agents", "coding", "languages", "finance"]
    data.sort(key=lambda d: order.index(d["id"]) if d["id"] in order else len(order))

    repos = {}
    for up in LIB.rglob("UPSTREAM.json"):
        u = json.loads(up.read_text())
        repos.setdefault(u["repo"], u["license"])
    credits = "".join(
        f'<li><a href="https://github.com/{html.escape(r)}">{html.escape(r)}</a>'
        f'<span>{html.escape(AUTHORS.get(r, ""))}</span><small>{html.escape(lic)}</small></li>'
        for r, lic in sorted(repos.items(), key=lambda x: x[0].lower()))

    page = (ROOT / "docs" / "_template.html").read_text()
    page = (page.replace("{{DATA}}", json.dumps(data, ensure_ascii=False))
                .replace("{{SKILL_COUNT}}", str(total))
                .replace("{{CREDITS}}", credits))
    (ROOT / "docs" / "index.html").write_text(page)
    print(f"docs/index.html built: {len(data)} branches, {total} skills, {len(repos)} credited repos")


if __name__ == "__main__":
    main()
