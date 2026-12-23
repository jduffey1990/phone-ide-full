Return the whole minutes from `start` to `end`.
Both are ISO 8601 timestamps with a UTC offset, possibly different offsets.

A flight leaving `'2025-06-01T22:30:00-06:00'` and landing `'2025-06-02T06:15:00-04:00'` takes `345` minutes.
The current version gets that wrong.
