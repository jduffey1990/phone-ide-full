`user.get("company", {})` returns `{}` only when the key is absent; for `"company": null` it returns `None`, and `.get("name")` on that raises `AttributeError`.
`user.get("company") or {}` covers both: absent gives `None`, null gives `None`, and `or` swaps either for `{}`.
`or` is safe here because a real company is a non-empty dict.
