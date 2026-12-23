Filter a list of mixed-type items down to the ones that match any of the given types.
The types are passed as any number of arguments after the list.
Return the filtered list.

```python
problem_11_type_filter([1, 'hello', 3.14, None, 42, 'world'], int, str)
# [1, 'hello', 42, 'world']
```

Hint: use `isinstance(item, types)` - `isinstance` accepts a tuple of types.
