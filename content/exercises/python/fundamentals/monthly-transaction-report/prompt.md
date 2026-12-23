Analyze a list of transactions and return a report with three parts.

Each transaction is a dict with these keys:

- `id`: str
- `account`: str
- `merchant`: str
- `amount`: str or number, and it might be invalid
- `category`: str
- `timestamp`: str in ISO format, like `'2025-01-15T10:30:00'`

Return a dict with these keys:

- `monthly_totals`: a dict of month to category to total, with the month written like `'2025-01'`
- `top_merchants`: the top 3 merchants by transaction count, each as a dict `{'merchant': str, 'count': int, 'total': float}`
- `invalid_ids`: the ids of the transactions that could not be processed

```python
txns = [
    {'id': 'T1', 'account': 'A1', 'merchant': 'Amazon', 'amount': '100.50',
     'category': 'shopping', 'timestamp': '2025-01-15T10:00:00'},
    {'id': 'T2', 'account': 'A1', 'merchant': 'Amazon', 'amount': '50.25',
     'category': 'shopping', 'timestamp': '2025-01-20T14:00:00'},
    {'id': 'T3', 'account': 'A2', 'merchant': 'Starbucks', 'amount': 'invalid',
     'category': 'food', 'timestamp': '2025-01-18T09:00:00'},
    {'id': 'T4', 'account': 'A1', 'merchant': 'Shell', 'amount': '45.00',
     'category': 'transport', 'timestamp': '2025-02-01T08:00:00'},
]
result = problem_16_advanced_analysis(txns)
result['monthly_totals']
# {'2025-01': {'shopping': 150.75}, '2025-02': {'transport': 45.0}}
result['top_merchants']
# [{'merchant': 'Amazon', 'count': 2, 'total': 150.75}, {'merchant': 'Shell', 'count': 1, 'total': 45.0}]
result['invalid_ids']
# ['T3']
```

Hints:

1. Use EAFP to convert amounts to float.
2. Use a nested `defaultdict` for `monthly_totals`.
3. Use `defaultdict(lambda: {'count': 0, 'total': 0.0})` for merchant tracking.
4. Parse the timestamp with `datetime.fromisoformat()` and format it with `strftime('%Y-%m')`.
5. Sort merchants by count and slice `[:3]`.
