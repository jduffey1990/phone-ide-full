Get the top `n` items of a dictionary by value.
`data` maps strings to numbers.
Return a list of `(key, value)` tuples for the `n` highest values, highest first.

```python
problem_9_top_n({'a': 5, 'b': 2, 'c': 8, 'd': 1, 'e': 6}, 3)
# [('c', 8), ('e', 6), ('a', 5)]
```

Hint: sort the items by value, highest first, then slice `[:n]`.
