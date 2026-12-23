Topic: "easier to ask forgiveness than permission" for nested lookups

WHAT YOU ARE WRITING
--------------------
    safe_lookup(data, path) -> value | None

    `data` is a (possibly) nested dict. `path` is a list of keys describing a
    route down into it: ["a", "b", "c"] means data["a"]["b"]["c"].
    Return the value at the end of the path, or None if ANY key along the way
    is missing (or a level isn't a dict).

THE PYTHONIC MOVE
-----------------
    EAFP - just try the access and catch the failure, rather than guarding
    every level with `if k in cur` (LBYL):
        cur = data
        try:
            for key in path:
                cur = cur[key]
            return cur
        except (KeyError, TypeError):
            return None

    KeyError covers a missing key; TypeError covers "tried to subscript
    something that isn't a dict" (e.g. an int) partway down.

REQUIREMENTS
------------
    - Full path present -> return the value at the end.
    - Any missing key / non-dict level -> None.
    - Empty path -> return data unchanged.

EXAMPLES
--------
    safe_lookup({"a": {"b": {"c": 1}}}, ["a", "b", "c"]) == 1
    safe_lookup({"a": {}}, ["a", "b"]) is None
    safe_lookup({"a": 5}, ["a", "b"]) is None        # 5["b"] -> TypeError
    safe_lookup({"x": 1}, []) == {"x": 1}
