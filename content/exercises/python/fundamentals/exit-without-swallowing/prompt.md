`with Transaction(db):` commits when the block finishes and rolls back when it raises.
The rollback happens, but the exception disappears, so the caller thinks the work succeeded.

Keep the commit and rollback, and let the exception continue to the caller.
