`resolve` turns a request path into `(name, kwargs)`, a view name and keyword arguments, like Django's URL resolver.

`patterns` is a list of `(route, name)`.
Routes contain `<type:name>` segments, with the types in `CONVERTERS`.
Each type there maps to a pair: the regex for one path segment, and the conversion to apply to the matched text.
The first route that matches the whole path wins.

```python
resolve([("articles/<int:year>/", "archive")], "articles/2026/")
# ("archive", {"year": 2026})
```

No match gives `None`.
