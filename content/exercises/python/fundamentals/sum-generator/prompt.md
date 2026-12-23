Topic: aggregate without building a throwaway list

WHAT YOU ARE WRITING
--------------------
    grand_total(orders) -> float

    `orders` is a list of dicts, each {"qty": int, "price": float}. Return the
    total value of all orders: the sum of qty * price across every order.

THE PYTHONIC MOVE
-----------------
    Feed sum() a GENERATOR expression (no square brackets) so no intermediate
    list is built - it streams one product at a time:
        sum(o["qty"] * o["price"] for o in orders)

    sum() of an empty iterable is 0, so empty input needs no special case.

REQUIREMENTS
------------
    - Return the numeric total (int 0 for empty input is fine).
    - Don't build an intermediate list (use a generator, not [ ... ]).

EXAMPLE
-------
    grand_total([{"qty": 2, "price": 3.0}, {"qty": 1, "price": 5.0}]) == 11.0
    grand_total([]) == 0
