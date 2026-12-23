Generate all unique pairs from a list: no duplicates and no item paired with itself.
Return the pairs as a list of tuples.

```python
problem_14_pairwise_combinations(['A', 'B', 'C', 'D'])
# [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'D'), ('C', 'D')]
```

Hint: a nested loop with `range(len(items))` and `range(i + 1, len(items))`.
