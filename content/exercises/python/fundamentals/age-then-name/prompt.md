Sort a list of people by age, youngest first, and by name alphabetically within the same age.
Each person is a dict with `'name'` and `'age'` keys.
Return the sorted list.

```python
people = [
    {'name': 'Charlie', 'age': 30},
    {'name': 'Alice', 'age': 25},
    {'name': 'Bob', 'age': 25},
]
problem_8_sort_nested(people)
# [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 25}, {'name': 'Charlie', 'age': 30}]
```

Hint: `key=lambda x: (x['age'], x['name'])` - tuples sort element by element.
