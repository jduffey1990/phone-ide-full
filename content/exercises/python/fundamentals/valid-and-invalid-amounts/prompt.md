Validate a list of entries by converting each `'amount'` to a float, and return the valid and invalid ones separately.
Each entry is a dict with `'id'` and `'amount'` keys.

Return a dict with two lists:

- `valid`: the entries whose amount converted, with the amount as a float
- `invalid`: the ids of the entries that failed

```python
data = [
    {'id': 'A1', 'amount': '100.50'},
    {'id': 'A2', 'amount': 'invalid'},
    {'id': 'A3', 'amount': 200},
]
result = problem_12_validate_and_convert(data)
result['valid']
# [{'id': 'A1', 'amount': 100.5}, {'id': 'A3', 'amount': 200.0}]
result['invalid']
# ['A2']
```

Hint: try the float conversion, catch exceptions, and build two lists.
