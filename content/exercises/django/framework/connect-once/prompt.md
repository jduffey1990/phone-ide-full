Receivers are connected when a module is imported.
One module was imported twice, under two names, so each import defined a fresh receiver function and connected it, and every new user got two welcome emails.

`send` calls every receiver in connection order and returns a list of `(receiver, result)`.

Make `connect` idempotent:

- A receiver connected again with the same `dispatch_uid` is ignored.
- Without a `dispatch_uid`, the same function object connected again is ignored.
- Different receivers all run, in the order they were first connected.
