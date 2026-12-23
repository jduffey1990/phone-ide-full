import csv
from collections import defaultdict


def totals_by_category(f):
    totals = defaultdict(float)
    for row in csv.DictReader(f):
        totals[row["category"]] += float(row["amount"])
    return dict(totals)
