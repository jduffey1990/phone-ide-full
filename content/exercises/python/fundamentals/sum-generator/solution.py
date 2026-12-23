def grand_total(orders):
    return sum(o["qty"] * o["price"] for o in orders)
