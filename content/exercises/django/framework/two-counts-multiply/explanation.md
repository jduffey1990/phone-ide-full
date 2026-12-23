Both annotations go into one query with two joins:

```sql
SELECT tour.*, COUNT(booking.id), COUNT(review.id)
FROM tour
LEFT JOIN booking ON booking.tour_id = tour.id
LEFT JOIN review ON review.tour_id = tour.id
GROUP BY tour.id;
```

Before grouping, every booking row is paired with every review row of the same tour, 3 times 2 is 6 rows, and both counts see all 6.
`distinct=True` makes it `COUNT(DISTINCT booking.id)`, which counts each booking once however many times it was repeated.

That fix works for counts of keys only.
`Sum("bookings__seats", distinct=True)` would add up distinct seat values, so two bookings of 2 seats would sum to 2.
For sums, or when the join product gets large, compute each aggregate in its own correlated subquery with `Subquery(...)` and `OuterRef("pk")`, so nothing multiplies.

Rule of thumb: one aggregate per multi-valued join. A second one needs `distinct=True` or a subquery.
