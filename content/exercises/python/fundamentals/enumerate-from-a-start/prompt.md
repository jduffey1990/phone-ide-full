Return a dict mapping index to item for a list `items`, with the numbering starting at `start`.
`start` defaults to 1.

```python
problem_13_enumerate_custom(['a', 'b', 'c'], start=10)
# {10: 'a', 11: 'b', 12: 'c'}
```

Hint: use `enumerate(items, start)` in a dict comprehension.
