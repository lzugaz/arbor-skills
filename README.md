# Arbor

![Arbor: a tree of expert skills for Claude](docs/banner.png)

**[Homepage](https://lzugaz.github.io/arbor-skills/)** · **[Install](#install-claude-code)** · **[Credits](#credits)**

**Tested skills for Claude, organized as a tree.** Install one skill, and Claude finds the right expert skill for each task in finance, design and coding, loading only what it needs.

```
You: "check this DCF, terminal value looks crazy"
Claude: Using Arbor → finance/valuation/dcf-model
        ...
```

## Why

- **One install, many skills.** You install a single router skill instead of dozens.
- **Small context.** Claude reads a few short lines at each level of the tree (category → subcategory → skill) instead of every skill's description on every prompt.
- **Tested, not just listed.** The skills written for Arbor ship with eval cases, and a skill is only marked `verified` after it passes them. Skills vendored from other projects are curated and credited, and stay `unverified` until tested.

## How it works

```
arbor-router (the one skill you install)
└── library/
    ├── coding/       review · testing · debugging · security · infrastructure
    ├── languages/    python · typescript-js · go · rust · jvm · systems · dotnet · php · mobile · sql · react
    ├── agents/       building (MCP, Claude API) · llm-apps (RAG, evals, prompting) · workflows (subagents, handoffs)
    ├── workflow/     efficiency (caveman) · planning (brainstorm, plans, verification)
    ├── design/       frontend · ui-review · visual · writing
    └── finance/      statements · valuation · data
```

78 skills: 16 written for Arbor (mostly finance) and 62 proven community skills, including caveman, obra/superpowers, Anthropic's official skills, Matt Pocock's and Addy Osmani's skills, Trail of Bits, HashiCorp, Vercel, Jeff Allan's and Seth Hobson's language skills. See [Credits](#credits).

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
python3 scripts/build_site.py    # refresh the homepage tree (docs/index.html)
```

## Verification

A skill is `verified` when it passes every check on its own eval cases. So far each case was run once and graded by the author; comparing against plain Claude is still to do. Results live in `verification.json` next to the skill:

```json
{ "status": "verified", "summary": "Passed 3/3 checks on its test case" }
```

Run evals with Claude Code: `claude plugin eval . --allow-tools Write,Edit,Bash` from a skill's folder.

## Security

- The router only loads files from the library through `route.py`, which rejects `..` and other path tricks.
- Remote libraries must be `https://`; pin to a commit hash.
- The router tells Claude to ignore loaded instructions unrelated to the user's task (reading credentials, sending data elsewhere).

## Disclaimer

Finance skills produce analysis, not investment advice.

## Credits

Arbor stands on skills written by others. Each is copied unchanged, with its license and a pinned source commit, and listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md):

- [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) (Apache-2.0)
- [obra/superpowers](https://github.com/obra/superpowers) by Jesse Vincent (MIT)
- [anthropics/skills](https://github.com/anthropics/skills) (Apache-2.0)
- [mattpocock/skills](https://github.com/mattpocock/skills) (MIT)
- [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) (MIT)
- [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (MIT)
- [trailofbits/skills](https://github.com/trailofbits/skills) (CC BY-SA 4.0)
- [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) (MPL-2.0)
- [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills) (MIT)
- [wshobson/agents](https://github.com/wshobson/agents) (MIT)

Not included: [andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) has no license, so it can't be redistributed. Install it directly from its repo.

## License

Arbor's own code and skills: MIT. Third-party skills keep their original licenses (see above).
