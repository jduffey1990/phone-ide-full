Turn a role string from a request into a `Role`.
Anything that is not one of the role values throws.

- `"editor"` gives `"editor"`
- `"Admin"` throws: that is a key, not a role
- `"toString"` throws
- `""` throws

Use the `Role` object, do not list the roles again.
