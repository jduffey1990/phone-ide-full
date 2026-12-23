Fetch `https://jsonplaceholder.typicode.com/users/<id>` for every id, with at most `limit` requests in flight at a time.

Return a pair of mappings, `[users, failed]`: the user by id for every request that worked, and the HTTP status by id for every request the server answered with an error status.

```text
Input:  ids = [1, 2, 3], where the server answers 404 for user 2
Output: [{"1": {"id": 1}, "3": {"id": 3}}, {"2": 404}]
```

A failure that is not an HTTP status (the network is down, the code has a bug) is not about one id.
It must not be recorded in `failed`: let it stop the whole call.
