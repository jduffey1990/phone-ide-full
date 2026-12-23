`run()` syncs several accounts in a `TaskGroup`, so when something fails it raises an `ExceptionGroup`.

Missing accounts (`NotFound`) are expected: collect their names and return them, sorted.
`str(error)` of a `NotFound` is the account name.
Any other failure is a real problem and must still raise, without the `NotFound` errors mixed in.

```python
# run() raises ExceptionGroup("sync", [NotFound("bob"), NotFound("amy")])
await missing_accounts(run)  # ["amy", "bob"]
```
