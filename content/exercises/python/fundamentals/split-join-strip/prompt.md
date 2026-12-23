Topic: str.split(sep) + per-field str.strip()

WHAT YOU ARE WRITING
--------------------
    normalize_row(line) -> list[str]

    `line` is one raw comma-separated string with sloppy whitespace:
        "  alice , 90 ,  ok  "
    Return the fields split on commas, each trimmed of surrounding whitespace:
        ["alice", "90", "ok"]

THE PYTHONIC MOVE
-----------------
    line.split(",") cuts on every comma; then strip() each piece:
        [field.strip() for field in line.split(",")]

    KNOW THE DIFFERENCE (mentioned, not tested here):
      - "a,,b".split(",")  -> ["a", "", "b"]   (keeps empty fields)
      - "a  b".split()     -> ["a", "b"]       (no-arg split collapses runs of
                                                whitespace and drops empties)

REQUIREMENTS
------------
    - Split on commas, strip each field.
    - Keep empty fields that result from adjacent commas (don't drop them).

EXAMPLE
-------
    normalize_row("  alice , 90 ,  ok  ") == ["alice", "90", "ok"]
    normalize_row("a,,b") == ["a", "", "b"]
