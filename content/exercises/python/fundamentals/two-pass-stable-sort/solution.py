def roster(players: list) -> list:
    by_name = sorted(players, key=lambda p: p["name"], reverse=True)
    return sorted(by_name, key=lambda p: p["team"])
