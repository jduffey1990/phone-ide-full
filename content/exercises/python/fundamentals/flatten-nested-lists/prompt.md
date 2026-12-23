Flatten an arbitrarily nested list.
Write it as a generator that yields every non-list item, in order, at any depth.

```python
list(flatten([1, [2, [3, 4], 5], 6]))  # [1, 2, 3, 4, 5, 6]
```
