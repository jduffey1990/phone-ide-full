import json


def total_revenue(f):
    data = json.load(f)
    return sum(order["total"] for order in data["orders"])
