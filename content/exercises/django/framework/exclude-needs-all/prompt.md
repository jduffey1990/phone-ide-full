Write `exclude(rows, **conditions)` over a list of dicts so it behaves the way Django's queryset `exclude()` does for exact matches.

```python
CUSTOMERS = [
    {"name": "Ada",   "city": "Denver",  "active": True},
    {"name": "Grace", "city": "Boulder", "active": False},
    {"name": "Linus", "city": "Denver",  "active": False},
    {"name": "Dana",  "city": None,      "active": False},
]
```

What should `exclude(CUSTOMERS, city="Denver", active=False)` return?

Decide, then write the function that gives that answer for any conditions.
