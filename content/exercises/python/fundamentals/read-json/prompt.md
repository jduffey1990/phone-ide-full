ADAPTED FOR THE PHONE: there is no file system here, so the function receives an already-open file-like object `f` (the tests pass `io.StringIO` holding the file's text) instead of a `path`. Everything else is the original drill.

Topic: open(...) + json.load   (same skeleton as the CSV drills, different parser)

WHAT YOU ARE WRITING
--------------------
    total_revenue(f) -> float

    `f` is an open JSON file shaped like:
        {
          "store": "Harbor Tours Demo",
          "orders": [
            {"id": 1, "customer": "ada", "items": [...], "total": 135.50},
            ...
          ]
        }
    Return the sum of every order's "total".

THE PYTHONIC MOVE
-----------------
    Same skeleton as drill 31 - `with open(...)` - but the *parser* changes.
    json.load reads straight from the open file handle and gives you Python
    objects: a JSON object becomes a dict, an array becomes a list:

        import json
        data = json.load(f)          # dict here
        return sum(o["total"] for o in data["orders"])

    THE CONTRAST WORTH KNOWING (vs the CSV drills):
      - csv gives every cell back as a STRING -> you had to float() it.
      - json PRESERVES TYPES: 135.50 comes back as a float already, "ada" as a
        str, [...] as a list. No conversion needed here.

    Note `json.load(f)` reads from a file handle; `json.loads(s)` parses a string
    you already have (drill 29 used loads on the HTTP body). Same parser, two doors.

REQUIREMENTS
------------
    - Open the file and parse with json.load (not loads).
    - Sum the "total" of each entry under the "orders" key.
    - Return a float (no str conversion needed - JSON already gave you numbers).

EXAMPLE
-------
    total_revenue(io.StringIO(orders_json_text)) == 325.50
