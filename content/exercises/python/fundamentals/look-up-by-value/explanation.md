Each member like `Status.OPEN` is a singleton instance of `Status` with `.name == "OPEN"` and `.value == "open"`.
A plain `Enum` does not define equality with its values, so `"open" == Status.OPEN` falls back to identity and is `False`.

`Status("open")` is not construction: `EnumMeta.__call__` looks the value up in `_value2member_map_` and returns the existing member, or raises `ValueError` if none matches.
`Status["OPEN"]` looks up by name instead and raises `KeyError`, which is why it fails the unknown-text test.

`StrEnum` (3.11+) members are real strings and compare equal to their values, a reasonable choice when they travel through JSON a lot.

Rule of thumb: convert at the boundary with `Status(value)`, and pass members around inside.
