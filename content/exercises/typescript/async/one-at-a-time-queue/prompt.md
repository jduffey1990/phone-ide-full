`queue.run(task)` should run tasks one at a time, in the order `run` was called, even when callers do not wait for each other.

Each `run` returns a promise for that task's own result or failure.
A failing task must not stop the tasks queued after it.
