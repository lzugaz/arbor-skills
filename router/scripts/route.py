#!/usr/bin/env python3
"""Walk the Arbor skill library one level at a time.

Usage:
  route.py ls                       # list categories
  route.py ls finance               # list subcategories of a category
  route.py ls finance/valuation     # list skills in a subcategory
  route.py get finance/valuation/dcf-model          # print a skill's SKILL.md
  route.py file finance/data/security-identifiers scripts/check_id.py
                                    # print one of a skill's bundled files
  route.py where                    # show where the library is read from

Source of the library, in order:
  1. ARBOR_LIBRARY env var (a local folder or an https:// base URL)
  2. "library" in ../config.json next to this script
  3. a "library" folder bundled next to the router (../library)

Remote libraries are cached in ~/.cache/arbor for CACHE_HOURS.
Only https URLs are accepted, and paths are restricted to the tree's own
characters, so the router can't be pointed at arbitrary files.
"""
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUTER_DIR = HERE.parent
CACHE_DIR = Path(os.path.expanduser("~/.cache/arbor"))
CACHE_HOURS = 12
SAFE_PATH = re.compile(r"^[a-z0-9][a-z0-9\-]*(/[a-z0-9][a-z0-9\-]*)*$")
SAFE_FILE = re.compile(r"^[A-Za-z0-9_\-]+(/[A-Za-z0-9_\-\.]+)*$")


def library_source() -> str:
    env = os.environ.get("ARBOR_LIBRARY")
    if env:
        return env
    cfg = ROUTER_DIR / "config.json"
    if cfg.exists():
        try:
            lib = json.loads(cfg.read_text()).get("library")
            if lib:
                return lib
        except json.JSONDecodeError:
            pass
    return str(ROUTER_DIR / "library")


def read(rel: str) -> str:
    src = library_source()
    if src.startswith("https://"):
        url = src.rstrip("/") + "/" + rel
        cache = CACHE_DIR / re.sub(r"[^A-Za-z0-9_.\-]", "_", url)
        if cache.exists() and time.time() - cache.stat().st_mtime < CACHE_HOURS * 3600:
            return cache.read_text()
        with urllib.request.urlopen(url, timeout=15) as resp:
            text = resp.read().decode("utf-8")
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cache.write_text(text)
        return text
    if src.startswith("http://"):
        sys.exit("Refusing a non-https library URL.")
    path = Path(src).expanduser() / rel
    if not path.exists():
        sys.exit(f"Not found in library: {rel}")
    return path.read_text()


def check(path: str, pattern=SAFE_PATH) -> str:
    path = path.strip("/")
    if path and not pattern.match(path):
        sys.exit(f"Invalid path: {path!r}")
    return path


def cmd_ls(path: str = "") -> None:
    path = check(path)
    rel = f"{path}/index.json" if path else "index.json"
    index = json.loads(read(rel))
    kind = index.get("children_kind", "entries")
    print(f"# {index.get('title', 'Arbor')} — {kind}")
    for c in index["children"]:
        tag = f" [{c['status']}]" if c.get("status") else ""
        src = f" (from {c['source']})" if c.get("source") else ""
        print(f"- {c['id']}{tag}{src}: {c['description']}")


def cmd_get(path: str) -> None:
    print(read(f"{check(path)}/SKILL.md"))


def cmd_file(path: str, name: str) -> None:
    print(read(f"{check(path)}/{check(name, SAFE_FILE)}"))


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    cmd, rest = args[0], args[1:]
    if cmd == "ls":
        cmd_ls(rest[0] if rest else "")
    elif cmd == "get" and len(rest) == 1:
        cmd_get(rest[0])
    elif cmd == "file" and len(rest) == 2:
        cmd_file(rest[0], rest[1])
    elif cmd == "where":
        print(library_source())
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
