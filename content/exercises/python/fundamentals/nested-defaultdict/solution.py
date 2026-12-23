from collections import defaultdict


def group_pax(bookings):
    totals = defaultdict(lambda: defaultdict(int))
    for b in bookings:
        totals[b["day"]][b["tour"]] += b["pax"]
    return totals
