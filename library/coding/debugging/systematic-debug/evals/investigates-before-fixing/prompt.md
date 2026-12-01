---
tags: [arbor]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Our nightly report job fails only on the 1st of each month with KeyError: '2026-11-31' in build_daily_rows(). Works every other day. Locally I can't reproduce it. What's going on?
