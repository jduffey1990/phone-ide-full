Calculate totals by month and category using a nested `defaultdict`.
Each transaction is a dict with `'month'`, `'category'` and `'amount'` keys.
Return a dict mapping month to category to total amount.

```python
txns = [
    {'month': '2025-01', 'category': 'food', 'amount': 50},
    {'month': '2025-01', 'category': 'food', 'amount': 30},
    {'month': '2025-01', 'category': 'transport', 'amount': 20},
    {'month': '2025-02', 'category': 'food', 'amount': 40},
]
problem_3_nested_totals(txns)
# {'2025-01': {'food': 80, 'transport': 20}, '2025-02': {'food': 40}}
```

Hint: use `defaultdict(lambda: defaultdict(int))` or `defaultdict(float)`.
