def reserve(take, sku: str, raw_qty: str):
    try:
        qty = int(raw_qty)
        return take(sku, qty)
    except ValueError:
        return None
