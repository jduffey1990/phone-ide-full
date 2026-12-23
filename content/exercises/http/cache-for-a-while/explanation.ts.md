`Map.get` returns `undefined` for a missing key, so storing `{ storedAt, value }` and testing the entry against `undefined` keeps a cached `null`, `0` or `[]` apart from a miss.
`fetch` does not reject on an error status, so check `res.ok` and throw before anything is stored.
`performance.now()` is the monotonic clock to pass in production.
