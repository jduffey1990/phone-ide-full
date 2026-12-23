def roster(players: list) -> list:
    return sorted(players, key=lambda p: (p["team"], p["name"]))
