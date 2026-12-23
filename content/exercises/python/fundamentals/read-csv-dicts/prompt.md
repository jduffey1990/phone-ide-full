ADAPTED FOR THE PHONE: there is no file system here, so the function receives an already-open file-like object `f` (the tests pass `io.StringIO` holding the file's text) instead of a `path`. Everything else is the original drill.

Topic: open(...) as a context manager + csv.DictReader

WHAT YOU ARE WRITING
--------------------
    read_rows(f) -> list[dict]

    `f` is an open CSV file whose first line is a header. Return a list of
    dicts, one per data row, mapping column name -> cell value (all strings).

    The sample file (pythonic_stuff/data/sales.csv) starts:
        date,category,item,amount
        2026-01-03,tours,Sunset Cruise,120.00
        ...

    So the first dict is:
        {"date": "2026-01-03", "category": "tours",
         "item": "Sunset Cruise", "amount": "120.00"}

THE PYTHONIC MOVE
-----------------
    Open the file in a `with` block (auto-closes), and let csv.DictReader pair
    the header row with each data row for you - no manual split(",") (which
    breaks on quoted commas anyway):

        import csv
        return list(csv.DictReader(f))

    - `newline=""` is the documented way to open a file for the csv module so it
      handles embedded newlines/line endings correctly.
    - DictReader yields one dict per row; list(...) drains the reader while the
      file is still open inside the `with`.

REQUIREMENTS
------------
    - Use the header row for keys (don't hard-code column names).
    - Values stay as strings - no type conversion here (that's drill 31).
    - Return a real list, not a lazy reader.

EXAMPLE
-------
    rows = read_rows(io.StringIO(sales_csv_text))
    rows[0]["item"] == "Sunset Cruise"
    rows[0]["amount"] == "120.00"     # still a string
