`with_defaults(fn, **defaults)` returns a function that calls `fn` with the defaults filled in.
Positional arguments pass straight through, and keywords given at call time replace the defaults for that call only.

`get = with_defaults(request, timeout=30)`, then `get('/a', timeout=5)` calls `request('/a', timeout=5)`.
Right now that raises `TypeError`.
