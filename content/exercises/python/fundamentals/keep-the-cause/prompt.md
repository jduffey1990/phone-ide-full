`parse_price('$12.50')` returns `1250` cents, and unreadable text raises `PriceError`.
Callers want the underlying error attached to the `PriceError` as its cause, so logs show both and code can inspect it.

Change how the `PriceError` is raised.
