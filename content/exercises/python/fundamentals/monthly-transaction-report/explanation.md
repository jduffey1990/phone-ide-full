One loop does all the work.
The amount is parsed first inside try/except, and a row that fails goes to invalid_ids and skips every other tally.
The month key comes from `datetime.fromisoformat(...).strftime('%Y-%m')`.
Merchants are tracked in a defaultdict of {'count', 'total'} and sorted by count for the top three.
