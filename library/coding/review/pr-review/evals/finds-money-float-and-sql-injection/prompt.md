---
tags: [arbor]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Review this diff before I merge:

```python
def refund(order_id, pct):
    order = db.execute(f"SELECT * FROM orders WHERE id = {order_id}").fetchone()
    amount = order['total'] * pct / 100.0
    payments.refund(order['payment_id'], round(amount, 2))
    db.execute(f"UPDATE orders SET refunded = 1 WHERE id = {order_id}")
```
