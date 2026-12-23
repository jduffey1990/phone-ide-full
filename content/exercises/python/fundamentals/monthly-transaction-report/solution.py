from collections import defaultdict
from datetime import datetime


def problem_16_advanced_analysis(transactions):
    monthly = defaultdict(lambda: defaultdict(float))
    merchants = defaultdict(lambda: {'count': 0, 'total': 0.0})
    invalid_ids = []

    for txn in transactions:
        try:
            amount = float(txn['amount'])
        except (TypeError, ValueError):
            invalid_ids.append(txn['id'])
            continue
        month = datetime.fromisoformat(txn['timestamp']).strftime('%Y-%m')
        monthly[month][txn['category']] += amount
        merchants[txn['merchant']]['count'] += 1
        merchants[txn['merchant']]['total'] += amount

    top = sorted(merchants.items(), key=lambda kv: kv[1]['count'], reverse=True)[:3]
    return {
        'monthly_totals': {m: dict(c) for m, c in monthly.items()},
        'top_merchants': [
            {'merchant': name, 'count': d['count'], 'total': d['total']}
            for name, d in top
        ],
        'invalid_ids': invalid_ids,
    }
