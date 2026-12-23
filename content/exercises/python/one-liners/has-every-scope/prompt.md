`granted` is an OAuth scope string, scopes separated by spaces.
Return whether every scope in `required` was granted.

`(['read'], 'readwrite admin')` is `False`: `readwrite` is not `read`.

One line.
