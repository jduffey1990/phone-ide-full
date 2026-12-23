`events` is a list of `(day, name)` pairs in no particular order.
Return `{day: [names]}`, names in their original order within each day.

`[('tue', 'b'), ('mon', 'a'), ('tue', 'c')]` gives `{'mon': ['a'], 'tue': ['b', 'c']}`.

One line, no nested scan over the events.
