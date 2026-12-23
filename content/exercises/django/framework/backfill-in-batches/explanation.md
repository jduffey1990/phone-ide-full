`Customer.objects.all()` in a `for` loop fetches the whole result and caches every row as a model instance.
Each `save()` is then an `UPDATE` of every column, its own round trip and its own commit: 5 million of each, and any column another process changed meanwhile gets overwritten with the stale value.

Each pass of the batched version is one statement:

```sql
UPDATE customer SET email_normalized = LOWER(TRIM(email))
WHERE id > 0 AND id <= 5000 AND email_normalized IS NULL;
```

The rows never travel to Python, the primary key index finds each range directly, and each statement commits on its own, so row locks are held for milliseconds.
The `IS NULL` filter is what makes a rerun cheap: finished ranges match nothing.
Ranges by primary key stay fast to the end, where `OFFSET` gets slower with every page because it scans the rows it skips.

`TRIM` in PostgreSQL removes spaces only, not tabs or newlines like Python's `strip()`. Check that the difference does not matter for your data.

Rule of thumb: backfill with set-based updates over key ranges, and make every batch safe to run twice.
