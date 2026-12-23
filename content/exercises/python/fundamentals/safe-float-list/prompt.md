Convert a list of mixed types (str, int, float, `None` and so on) to floats.
Use `None` for any value that cannot be converted.
Return the list of floats and `None`s.

```python
problem_10_safe_float_conversion(['3.14', 42, 'hello', None, '100'])
# [3.14, 42.0, None, None, 100.0]
```

Hint: use try/except (the EAFP pattern) with a list comprehension or a loop.
