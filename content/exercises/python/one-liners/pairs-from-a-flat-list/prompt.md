A command line gave settings as one flat list, key then value.
Turn it into a dict.

`['host', 'db', 'port', '5432']` gives `{'host': 'db', 'port': '5432'}`.

One line, no slicing, no indexing.
