Sort the items of a dictionary by value, highest first, and return them as a list of `(key, value)` tuples.
`data` maps strings to numbers.

```python
problem_7_sort_by_value({'a': 5, 'b': 2, 'c': 8, 'd': 1})
# [('c', 8), ('a', 5), ('b', 2), ('d', 1)]
```

Hint: `sorted(data.items(), key=lambda x: x[1], reverse=True)`
