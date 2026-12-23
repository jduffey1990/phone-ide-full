def daily_temperatures(temps: list[int]) -> list[int]:
    final = [0] * len(temps)
    stacked = []
    for idx, temp in enumerate(temps):
        if len(stacked) == 0:
            stacked.append((idx, temp))
        elif stacked[-1][1] < temp:
            while len(stacked) and stacked[-1][1] < temp:
                prev_idx = stacked[-1][0]
                final[prev_idx] = idx - prev_idx
                stacked.pop()
            stacked.append((idx, temp))
        else:
            stacked.append((idx, temp))

    if len(stacked):
        for day in stacked:
            final[day[0]] = 0

    return final
