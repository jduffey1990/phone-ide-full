A default parameter is evaluated at each call that leaves the argument out, so the real `fetch` is looked up only when nobody passed one.

`res.json()` reads the body to the end, and that is what lets the connection go.
A response whose body is never read keeps its connection until the garbage collector gets to it; call `res.body?.cancel()` when you do not want the body.
