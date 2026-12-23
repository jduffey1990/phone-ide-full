Fetch every id at once and report on all of them, even when some fail.

Return two dicts: results for ids that worked, and the exception for ids that failed.

```python
ok, failed = await fetch_report([1, 2, 3], fetch)
# ok == {1: "item 1", 3: "item 3"}
# failed == {2: ValueError("no item 2")}
```
