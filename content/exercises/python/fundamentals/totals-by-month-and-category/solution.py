from collections import defaultdict


def problem_3_nested_totals(transactions):
    final = defaultdict(lambda: defaultdict(int))

    for txn in transactions:
        final[txn['month']][txn['category']] += txn['amount']

    return {
        month: dict(categories)
        for month, categories in final.items()
    }
