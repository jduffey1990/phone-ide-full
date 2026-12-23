`urlencode` accepts a list of `(name, value)` tuples as well as a dict, and a list can repeat a name.
A dict cannot, but `urlencode({"id": ids}, doseq=True)` expands a list value into repeated keys.
Without `doseq`, the list is passed through `str` and the server receives the text `[3, 1]`.
