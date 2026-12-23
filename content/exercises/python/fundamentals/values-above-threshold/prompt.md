Filter a dictionary so it only includes the values above `threshold`.
`data` maps strings to numbers.
Return the filtered dict.

```python
problem_6_filter_dict({'a': 10, 'b': 5, 'c': 15, 'd': 3}, 7)
# {'a': 10, 'c': 15}
```

Hint: use a dict comprehension with an `if` condition.
