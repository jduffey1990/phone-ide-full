Fetch every id at once, but give the whole batch one deadline of `seconds`.

Return `{id: result}` for the fetches that finished in time and leave the rest out.
Fetches still running at the deadline must be stopped before `fetch_within` returns.
If everything finishes early, return right away instead of waiting out the deadline.

```python
await fetch_within([1, 2, 3], fetch, 0.5)
# {1: "item 1", 3: "item 3"} when fetch 2 is still running at 0.5 s
```
