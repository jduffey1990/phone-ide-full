Handle every job with exactly `workers` long-lived worker tasks that each take jobs from a shared queue until there are none left.

Return the results in the order of `jobs`.
No worker task may still exist when `run_pool` returns.

`await run_pool(["a", "b", "c", "d"], handle, 2)` returns `[handle("a"), handle("b"), handle("c"), handle("d")]` using two workers.
