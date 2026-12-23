`fetch_all` starts every fetch at once.
With 10,000 ids that is 10,000 open connections, and the server starts refusing them.

Change it so no more than `limit` fetches are in flight at any moment, while still running `limit` at a time.
Results stay in the order of `ids`.
