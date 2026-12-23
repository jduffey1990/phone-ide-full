def lane_order(times: list) -> list:
    return sorted(range(len(times)), key=lambda lane: times[lane])
