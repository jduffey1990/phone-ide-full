Return the effective settings: everything from `defaults`, with `overrides` replacing any shared keys.
Neither input may change.

`({'tz': 'UTC', 'lang': 'en'}, {'tz': 'MST'})` gives `{'tz': 'MST', 'lang': 'en'}`.

One line.
