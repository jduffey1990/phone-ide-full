`dict.get(key, default)` checks whether the key exists, and only if it does not, returns `default`.
`{"address": None}` has the key, so `user.get("address", {})` returns the stored `None`, and `None.get` raises `AttributeError`.

`user.get("address") or {}` covers both cases: missing gives `None`, a stored `null` gives `None`, and `or` replaces any falsy value with `{}`.
An empty dict address is falsy too, which is harmless here because it has no city either.

Rule of thumb: JSON from someone else can hold `null` anywhere, so default with `or` when `None` and missing mean the same thing.
