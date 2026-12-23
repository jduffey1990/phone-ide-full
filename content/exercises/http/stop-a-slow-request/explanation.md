There are two ways to stop waiting for a request, and only one of them stops the request.

Racing the request against a timer and taking whichever finishes first gives the caller its answer on time, but the loser keeps running: the connection stays open, the bytes keep downloading, and the server keeps working for a client that has already left.
Cancelling tells the HTTP layer to close the connection, and the pending request then fails at whatever point it had reached, sending or reading the body.

That failure arrives as a generic "cancelled" or "timed out" error, and the same kind of error can come from somewhere else: the user cancelled, or a layer below had its own timeout.
So the error type alone does not say why it happened.
Ask the thing you own, your own deadline, whether it fired, and relabel the error as a timeout only then.
Everything else keeps its own message.

The deadline also has to be cleaned up on every path.
A timer left behind after a fast answer fires later for a request that is long finished, and in a long-lived process thousands of those pile up.

Rule of thumb: cancel on timeout, check whose deadline fired before naming the error, and clear the timer on the way out.
