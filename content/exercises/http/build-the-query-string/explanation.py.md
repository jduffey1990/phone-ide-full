`urllib.parse.urlencode` is the builder: it takes a dict or a list of pairs, calls `str` on each value, and encodes with `quote_plus`.
It does not skip `None`: `urlencode({"sort": None})` sends the text `sort=None`, which is why the filter comes first and tests `is not None`.
