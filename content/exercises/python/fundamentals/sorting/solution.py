def rank_tours(tours):
    ranked = sorted(tours, key=lambda t: (-t["bookings"], t["name"]))
    return [t["name"] for t in ranked]
