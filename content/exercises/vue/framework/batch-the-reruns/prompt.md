Setting three refs in a row should re-render a component once, not three times.

Write `queueJob(job)`:

- The job does not run right away: it runs after the current synchronous code finishes.
- Queued several times before then, it runs once.
- Jobs run in the order they were first queued, including jobs queued by a job that is running.
- Once a job has run, queueing it again runs it again.

`nextTick()` is written for you: it resolves after the pending jobs have run.
