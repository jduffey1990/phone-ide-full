def sort_by_custom_order(items, order):
    rank = {v: i for i, v in enumerate(order)}
    return sorted(items, key=rank.get)
