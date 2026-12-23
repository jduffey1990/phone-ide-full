`before.get(key)` with no default returns `None` for a new key, so a new field set to `None` looks unchanged.
A private sentinel, `_MISSING = object()`, passed as the default cannot equal any real value: `before.get(key, _MISSING) != value`.
