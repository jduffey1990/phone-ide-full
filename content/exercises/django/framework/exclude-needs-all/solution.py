def exclude(rows, **conditions):
    return [row for row in rows if not all(row.get(k) == v for k, v in conditions.items())]
