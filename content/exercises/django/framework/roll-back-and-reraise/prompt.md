Write `atomic(store)` so that a block like this is all or nothing:

```python
with atomic(balances):
    balances["ada"] -= 70
    balances["bob"] += 70
```

`store` is a dict.
If the block raises, `store` must end exactly as it was when the block started, and the caller must still see the exception.
If the block finishes, its changes stay.
