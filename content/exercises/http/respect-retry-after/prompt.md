Given a response that is going to be retried, decide how many seconds to wait before retry number `attempt` (0 for the first retry).

- If the response has a `Retry-After` header holding a whole number of seconds, wait that long.
- Otherwise wait `base * 2 ** attempt`.
- Never wait longer than `cap`.

```text
Input:  headers = {"Retry-After": "7"}, attempt = 0, base = 0.5, cap = 30
Output: 7

Input:  headers = {}, attempt = 3, base = 0.5, cap = 30
Output: 4

Input:  headers = {"retry-after": "3600"}, attempt = 0, base = 0.5, cap = 30
Output: 30
```

Header names can arrive in any letter case: `Retry-After`, `retry-after`, `RETRY-AFTER`.
`Retry-After` can also hold an HTTP date; treat anything that is not a whole number as missing.
