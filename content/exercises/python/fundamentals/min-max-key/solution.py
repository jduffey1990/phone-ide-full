def cheapest(tours):
    winner = min(tours, key=lambda t: t["price"], default=None)
    return winner["name"] if winner is not None else None
