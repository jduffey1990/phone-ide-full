def free_slots(busy: list[list[int]], day_start: int, day_end: int) -> list[list[int]]:
    free = []
    cursor = day_start
    for start, end in sorted(busy):
        if start >= day_end:
            break
        if start > cursor:
            free.append([cursor, start])
        cursor = max(cursor, end)
    if cursor < day_end:
        free.append([cursor, day_end])
    return free
