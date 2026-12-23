def spread(readings) -> tuple:
    values = list(readings)
    return min(values), max(values)
