`runInOrder(tasks)` runs async tasks one at a time: each task is a function returning a promise, and the next one starts only after the previous one has finished.

It resolves to the list of results, in task order.

Write it without a loop statement.
