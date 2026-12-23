Calling an async function starts its request at once and returns a promise.
In the starting code the first `await` suspends the function before the second call is even made.
`Promise.all([a, b])` takes two promises that are already running and resolves with their values in argument order.
