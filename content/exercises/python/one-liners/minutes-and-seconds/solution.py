def minutes_and_seconds(total_seconds: int) -> tuple[int, int]:
    return divmod(total_seconds, 60)
