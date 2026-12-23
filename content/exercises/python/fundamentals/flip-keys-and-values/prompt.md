Invert a dictionary with a dict comprehension: `original` maps key to value, and the result maps value to key.

```python
problem_5_invert_dict({'a': 1, 'b': 2, 'c': 3})
# {1: 'a', 2: 'b', 3: 'c'}
```

Hint: `{value: key for key, value in original.items()}`
