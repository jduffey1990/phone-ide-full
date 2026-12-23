Calculate the average of each sliding window of `window_size` numbers in a list.
Return the list of averages.

```python
problem_15_sliding_window([1, 2, 3, 4, 5], 3)
# [2.0, 3.0, 4.0]
```

The windows are `[1, 2, 3]` = 2.0, `[2, 3, 4]` = 3.0 and `[3, 4, 5]` = 4.0.

Hint: loop from 0 to `len(numbers) - window_size + 1`, slice and average.
