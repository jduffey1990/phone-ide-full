`CREATE INDEX` takes a `SHARE` lock on the table: reads continue, but every `INSERT`, `UPDATE`, and `DELETE` waits until the build finishes.

`CREATE INDEX CONCURRENTLY` takes a weaker lock that lets writes continue.
It scans the table twice and waits for transactions that started before it, so it is slower, but nothing queues behind it.
PostgreSQL refuses to run it inside a transaction block, and Django wraps each migration in a transaction by default, hence `atomic = False`.

If a concurrent build fails partway, it leaves an `INVALID` index behind. Drop it with `DROP INDEX CONCURRENTLY` and run again.
The operation changes migration state exactly like `AddIndex`, so the model's `Meta.indexes` stays as `makemigrations` wrote it; you only swap the operation.

Rule of thumb: on a large live table, every index goes in its own non-atomic migration, built concurrently.
