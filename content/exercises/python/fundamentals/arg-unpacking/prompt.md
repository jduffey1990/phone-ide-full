Topic: spread a list into positional args and a dict into keyword args

WHAT YOU ARE WRITING
--------------------
    call_with(fn, args, kwargs) -> result

    Invoke `fn`, spreading the list `args` as positional arguments and the
    dict `kwargs` as keyword arguments, and return whatever fn returns:
        call_with(fn, [1, 2], {"c": 3})   should call   fn(1, 2, c=3)

THE PYTHONIC MOVE
-----------------
    At a call site, `*` spreads a sequence into positional slots and `**`
    spreads a dict into keyword slots:
        return fn(*args, **kwargs)

    (Same star syntax you used to COLLECT in `head, *rest = ...` - here it
    does the reverse: it SPREADS.)

REQUIREMENTS
------------
    - Return fn's return value.
    - args may be empty; kwargs may be empty.

EXAMPLE
-------
    call_with(lambda a, b, c: a + b + c, [1, 2], {"c": 3}) == 6
    call_with(lambda x: x.upper(), ["hi"], {}) == "HI"
