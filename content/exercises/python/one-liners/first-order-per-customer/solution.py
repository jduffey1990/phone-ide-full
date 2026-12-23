def first_orders(orders: list) -> dict:
    return {o["customer"]: o["id"] for o in reversed(orders)}
