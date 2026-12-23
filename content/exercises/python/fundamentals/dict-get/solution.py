def tally(pairs):
    totals = {}
    for key, amount in pairs:
        totals[key] = totals.get(key, 0) + amount
    return totals
