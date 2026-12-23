The migration for this emits a partial unique index:

```sql
CREATE UNIQUE INDEX one_active_booking_per_customer_tour
  ON booking (tour_id, customer_id)
  WHERE cancelled_at IS NULL;
```

Only rows matching the `WHERE` are in the index, so cancelled bookings never collide with anything and a customer can rebook as often as they cancel.
A plain `unique_together = ["tour", "customer"]` would forbid the rebooking, and a view that checks `exists()` before `create()` has a race window two quick taps can slip through.
The index makes the second concurrent insert fail with `IntegrityError` no matter which code path wrote it.

Since Django 4.1, `Model.full_clean()` and `ModelForm` validate constraints too, so a form gets a friendly error before the database has to refuse.
PostgreSQL and SQLite support the condition. MySQL does not, and Django skips the constraint there with a warning.

Rule of thumb: rules about which rows may coexist belong in a constraint, and "only while active" is a condition on it.
