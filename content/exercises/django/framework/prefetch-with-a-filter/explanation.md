`prefetch_related("bookings")` fills a cache that only `tour.bookings.all()` reads.
Any other method on the manager, `.filter()` included, builds a brand new queryset, and the cache is ignored.
So the stub runs 1 query for tours, 1 wasted prefetch, then 40 filtered queries.

`Prefetch` lets you hand the prefetch your own queryset.
Django runs it once for all the tours:

```sql
SELECT booking.*, customer.* FROM booking
JOIN customer ON customer.id = booking.customer_id
WHERE booking.cancelled_at IS NULL AND booking.tour_id IN (1, 2, ..., 40);
```

Then it groups the rows by `tour_id` in Python, and `to_attr` stores each group as a plain list on its tour.
Two queries total, and the `select_related` inside rides along as a join.

Rule of thumb: after `prefetch_related`, only `.all()` is free. If you need a subset, say so in a `Prefetch`.
