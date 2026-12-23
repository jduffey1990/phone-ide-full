Between "no row found" and "insert" there is always a gap, however small, and another request can insert in it.
Checking again does not close the gap, it only moves it.
Only the database can decide atomically, and it does so through the unique index: the second insert fails with `IntegrityError`.

That failure is information, not a crash: it means the row now exists, so read it.
Django's `QuerySet.get_or_create` is exactly this: `get()`, and on `DoesNotExist`, `create()` inside `transaction.atomic()`, and on `IntegrityError`, `get()` again.
The `atomic()` matters on PostgreSQL, where any error aborts the surrounding transaction: the savepoint lets the code roll back just the failed insert and keep going.
It all depends on a real unique constraint on the lookup fields. Without one, both inserts succeed and you have two users.

Rule of thumb: enforce uniqueness in the database and treat the conflict as the normal path for the loser.
