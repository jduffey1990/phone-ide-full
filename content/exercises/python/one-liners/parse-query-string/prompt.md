Turn a query string into a dict.
A bare key with no `=` gets `''`, a value may itself contain `=`, and empty pieces are ignored.

`'a=1&flag&token=x=y'` gives `{'a': '1', 'flag': '', 'token': 'x=y'}`.

One line, no regex.
