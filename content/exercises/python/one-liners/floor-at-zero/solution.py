def floor_at_zero(counts: list) -> list:
    return [c if c > 0 else 0 for c in counts]
