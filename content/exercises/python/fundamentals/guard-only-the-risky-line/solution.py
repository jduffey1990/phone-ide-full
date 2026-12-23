def reserve(take, sku: str, raw_qty: str):
    try:
        qty = int(raw_qty)
    except ValueError:
        return None
    else:
        return take(sku, qty)
