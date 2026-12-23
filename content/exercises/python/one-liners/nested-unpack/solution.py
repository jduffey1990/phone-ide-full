def line_totals(lines: list) -> dict:
    return {sku: qty * price for sku, (qty, price) in lines}
