Group items by their category using `defaultdict(list)`.
Each item is a dict with `'name'` and `'category'` keys.
Return a dict mapping each category to the list of item names in it.

```python
items = [
    {'name': 'apple', 'category': 'fruit'},
    {'name': 'carrot', 'category': 'vegetable'},
    {'name': 'banana', 'category': 'fruit'},
]
problem_2_group_by_category(items)
# {'fruit': ['apple', 'banana'], 'vegetable': ['carrot']}
```

Hint: use `defaultdict(list)` and append each name to its category.
