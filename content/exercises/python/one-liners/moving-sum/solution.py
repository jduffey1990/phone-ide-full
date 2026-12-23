def window_sums(readings: list, k: int) -> list:
    return [sum(readings[i:i + k]) for i in range(len(readings) - k + 1)]
