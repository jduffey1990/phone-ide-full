Fetch every id at the same time and return `(id, result)` pairs in the order the fetches finish, fastest first.

If fetch 3 finishes first, then 1, then 2:

```python
await in_finish_order([1, 2, 3], fetch)
# [(3, "item 3"), (1, "item 1"), (2, "item 2")]
```
