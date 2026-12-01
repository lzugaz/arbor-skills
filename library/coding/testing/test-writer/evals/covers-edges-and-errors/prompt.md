---
tags: [arbor]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Write pytest tests for this:

```python
def split_bill(total_cents: int, people: int) -> list[int]:
    if people <= 0:
        raise ValueError('people must be positive')
    base, extra = divmod(total_cents, people)
    return [base + 1 if i < extra else base for i in range(people)]
```
