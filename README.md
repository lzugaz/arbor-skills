# Arbor

**Tested skills for Claude, organized as a tree.** Install one skill, and Claude finds the right expert skill for each task in finance, design and coding, loading only what it needs.

```
You: "check this DCF, terminal value looks crazy"
Claude: Using Arbor → finance/valuation/dcf-model
        ...
```

## Why

- **One install, many skills.** You install a single router skill instead of dozens.
- **Small context.** Claude reads a few short lines at each level of the tree (category → subcategory → skill) instead of every skill's description on every prompt.
- **Tested, not just listed.** Every skill ships with eval cases, and a skill is only marked `verified` after it beats plain Claude on them.

## How it works

```
arbor-router (installed skill)
└── library/
    ├── finance/
    │   ├── statements/   analyze-10k, ratio-analysis
    │   ├── valuation/    dcf-model, comps
    │   └── data/         security-identifiers, reconciliation
    ├── design/
    │   ├── ui-review/    ui-critique, accessibility-audit
    │   ├── visual/       color-palette
    │   └── writing/      ux-microcopy
    └── coding/
        ├── review/       pr-review
        ├── testing/      test-writer
        └── debugging/    systematic-debug
```

The router runs `scripts/route.py` to walk the tree:

```bash
route.py ls                          # categories
route.py ls finance                  # subcategories
route.py ls finance/valuation        # skills, with verified/unverified status
route.py get finance/valuation/dcf-model
```

If nothing fits, Claude skips Arbor and answers normally. A wrong skill is worse than no skill.

## Install (Claude Code)

```bash
git clone https://github.com/<you>/arbor-skills.git
cd arbor-skills
python3 install.py            # bundles the library, works offline
```

Or keep the library on GitHub so updates arrive without reinstalling. Pin to a commit so nothing can change under you:

```bash
python3 install.py --remote https://raw.githubusercontent.com/<you>/arbor-skills/<commit>/library
```

Other options: `--project` installs into `./.claude/skills`; `--uninstall` removes it.

## Add a skill

1. Create `library/<category>/<subcategory>/<skill-name>/SKILL.md` with `name` and `description` front matter.
2. Add at least one eval case in `evals/<case-name>/` (`prompt.md`, `case.yaml`, `graders/`).
3. Run:

```bash
python3 scripts/build_index.py   # regenerate the tree indexes
python3 scripts/validate.py      # structure, naming, evals, up-to-date indexes
```

## Verification

A skill is `verified` when it wins against plain Claude on its eval cases (blind-judged, same model, same prompt). Results live in `verification.json` next to the skill:

```json
{ "status": "verified", "summary": "won 4/4 cases vs baseline, 2026-12-03" }
```

Run evals with Claude Code: `claude plugin eval . --allow-tools Write,Edit,Bash` from a skill's folder.

## Security

- The router only loads files from the library through `route.py`, which rejects `..` and other path tricks.
- Remote libraries must be `https://`; pin to a commit hash.
- The router tells Claude to ignore loaded instructions unrelated to the user's task (reading credentials, sending data elsewhere).

## Disclaimer

Finance skills produce analysis, not investment advice.

## License

MIT
