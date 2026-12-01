#!/usr/bin/env python3
"""Install the Arbor router skill for Claude Code.

  python3 install.py                 # bundle the library with the router (works offline)
  python3 install.py --remote URL    # router reads the library from an https URL instead,
                                     # e.g. https://raw.githubusercontent.com/<you>/arbor-skills/<commit>/library
  python3 install.py --project       # install into ./.claude/skills instead of ~/.claude/skills
  python3 install.py --uninstall

Pinning --remote to a commit hash (not a branch) means the skills you get can't
change underneath you without you reinstalling.
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL_NAME = "arbor-router"


def main() -> None:
    ap = argparse.ArgumentParser(description="Install the Arbor router skill.")
    ap.add_argument("--remote", help="https URL of the library folder")
    ap.add_argument("--project", action="store_true", help="install into ./.claude/skills")
    ap.add_argument("--uninstall", action="store_true")
    args = ap.parse_args()

    base = (Path.cwd() if args.project else Path.home()) / ".claude" / "skills"
    target = base / SKILL_NAME

    if args.uninstall:
        if target.exists():
            shutil.rmtree(target)
            print(f"Removed {target}")
        else:
            print("Arbor is not installed there.")
        return

    if args.remote and not args.remote.startswith("https://"):
        sys.exit("--remote must be an https:// URL")

    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(HERE / "router", target)

    if args.remote:
        (target / "config.json").write_text(json.dumps({"library": args.remote}, indent=2) + "\n")
        mode = f"remote library at {args.remote}"
    else:
        shutil.copytree(HERE / "library", target / "library",
                        ignore=shutil.ignore_patterns("evals", "__pycache__"))
        mode = "bundled library (offline)"

    print(f"Installed {SKILL_NAME} to {target} using {mode}.")
    print("Start a new Claude Code session; Arbor loads automatically for finance, design and coding tasks.")


if __name__ == "__main__":
    main()
