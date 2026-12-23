`Signal.connect` computes a lookup key, `(dispatch_uid, id(sender))` when you pass a uid and `(id(receiver), id(sender))` otherwise, and skips the connect if that key is already registered.
Identity only helps when the very same function object comes back.
A module imported under two names runs its body twice and defines two different function objects, so only a name you choose, the `dispatch_uid`, can tell Django they are the same receiver.

Django also holds receivers through weak references by default.
A receiver defined inside a function and connected with `weak=True` can be garbage collected right after, and then it silently never fires.

Rule of thumb: connect receivers in `AppConfig.ready()`, at module level, with a `dispatch_uid`.
