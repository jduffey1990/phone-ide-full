Two tickers running together should take turns.

```python
log = []
await asyncio.gather(ticker(log, "a", 3), ticker(log, "b", 3))
log == ["a", "b", "a", "b", "a", "b"]
```

`ticker(log, name, times)` appends `name` to `log` `times` times, and other tasks should get to run after each one.
Right now one ticker runs all the way through before the other starts, even though it awaits on every pass.
Make them take turns.
