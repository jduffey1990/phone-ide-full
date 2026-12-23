ADAPTED FOR THE PHONE: there is no file system here, so the function receives an already-open file-like object `f` (the tests pass `io.StringIO` holding the file's text) instead of a `path`. Everything else is the original drill.

Topic: csv.DictReader + float() conversion + defaultdict accumulator

WHAT YOU ARE WRITING
--------------------
    totals_by_category(f) -> dict[str, float]

    Read the sales CSV (an open file object) (header: date,category,item,amount) and return a dict
    mapping each `category` to the SUM of its `amount` values.

    Remember: csv gives every cell back as a STRING, so "120.00" must be
    converted with float() before you can add it.

    For the sample sales.csv text the answer is:
        {"tours": 250.50, "rentals": 90.00, "food": 15.50}

THE PYTHONIC MOVE
-----------------
    Stream rows with DictReader and accumulate into a defaultdict(float) so you
    never check "is this category here yet?":

        import csv
        from collections import defaultdict

        totals = defaultdict(float)
        for row in csv.DictReader(f):
            totals[row["category"]] += float(row["amount"])
        return dict(totals)

    Returning dict(totals) hands back a plain dict (nice for ==-comparison and so
    callers don't accidentally rely on auto-vivifying missing keys).

REQUIREMENTS
------------
    - Convert amount with float() before summing.
    - Sum per category; categories appear in the order first seen.
    - Return a plain dict.

EXAMPLE
-------
    totals_by_category(io.StringIO(sales_csv_text)) == \
        {"tours": 250.50, "rentals": 90.00, "food": 15.50}
