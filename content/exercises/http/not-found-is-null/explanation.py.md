`fetch_json` raises `FetchError` for every non-2xx status, so the decision lives in the `except` block.
Catch `FetchError` only, return `None` when `e.status == 404`, and use a bare `raise` for the rest: it re-raises the same exception with its traceback intact.
