`reserve(take, sku, raw_qty)` parses `raw_qty` and calls `take(sku, qty)`.
Unreadable `raw_qty` means `None`.
But `take` raises `ValueError` itself when stock runs short, and that error is being swallowed into `None` too.

Return `None` only for unreadable input, and let every error from `take` reach the caller.
