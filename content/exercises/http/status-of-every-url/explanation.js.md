`Promise.all` resolves in argument order and rejects as soon as any input rejects.
An `async` callback with its own `try`/`catch` never rejects, so `Promise.all` over those always resolves.
`Promise.allSettled` is the built-in alternative: it reports `fulfilled` or `rejected` per item, and you map the rejected ones to `null` afterwards.
