def by_due(tasks: list) -> list:
    return sorted(tasks, key=lambda t: (t["due"] is None, t["due"]))
