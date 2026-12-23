def format_receipt(items):
    return [f"{name:<8}{price:>7.2f}" for name, price in items]
