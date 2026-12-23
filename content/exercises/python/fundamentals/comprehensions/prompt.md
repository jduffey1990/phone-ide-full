Topic: {k: v for x in seq if cond}  - build-and-filter in one expression

WHAT YOU ARE WRITING
--------------------
    index_emails(users) -> dict[str, str]

    `users` is a list of dicts, each shaped like:
        {"name": "Alice", "email": "Alice@Example.COM", "active": True}

    Return a dict mapping  name -> email  but:
        - INCLUDE only users where active is True
        - the email value must be LOWERCASED

THE PYTHONIC MOVE
-----------------
    One dict comprehension does the filter (if) and the transform (.lower())
    together - no manual loop, no `result = {}` + `result[...] = ...`:

        {u["name"]: u["email"].lower() for u in users if u["active"]}

REQUIREMENTS / EDGE CASES
-------------------------
    - Inactive users are dropped entirely (not present as keys).
    - If two active users share a name, last-one-wins is fine (that's normal
      dict-comprehension behavior - don't write extra code to handle it).
    - Empty input -> {}.

EXAMPLE
-------
    index_emails([
        {"name": "Alice", "email": "Alice@Example.COM", "active": True},
        {"name": "Bob",   "email": "BOB@x.io",          "active": False},
        {"name": "Cara",  "email": "cara@x.io",         "active": True},
    ]) == {"Alice": "alice@example.com", "Cara": "cara@x.io"}
