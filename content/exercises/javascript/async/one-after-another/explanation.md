A task starts the moment its function is called.
`tasks.map((task) => task())` calls every one of them in the same synchronous loop, so they are all in flight before anything is awaited.

The reduce builds one long chain instead.
Each step attaches a `.then` to the promise from the step before, and only inside that callback, which runs after the previous task resolved, does it call `task()`.
The accumulator is the promise of the results so far, starting from `Promise.resolve([])`.

A rejection anywhere skips every later `.then` and rejects the whole chain, so later tasks never start.

Rule of thumb: inside an async function, `for (const task of tasks) results.push(await task())` says the same thing more plainly.
The reduce form is worth knowing because it shows what `await` in a loop actually builds.
