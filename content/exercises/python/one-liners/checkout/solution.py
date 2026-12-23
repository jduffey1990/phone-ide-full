def checkout(cart: dict[str, int], item: str) -> int:
    return cart.pop(item, 0)
