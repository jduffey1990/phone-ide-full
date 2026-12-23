from collections import defaultdict


def flatten_data(transactions):
    final = defaultdict(float)
    for tx in transactions:
        final[tx["status"]] += tx["total"]
    return final
