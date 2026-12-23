`orders` is a reverse foreign key, so each customer has many orders and the filter needs a join.
Within one `filter()` call Django reuses a single join, so both conditions test the same order row:

```sql
SELECT DISTINCT customer.* FROM customer
JOIN "order" o ON o.customer_id = customer.id
WHERE o.status = 'paid' AND o.total_cents > 10000;
```

Each chained `filter()` on a multi-valued relation gets its own join, so the stub's SQL is `JOIN "order" o1 ... JOIN "order" o2 ... WHERE o1.status = 'paid' AND o2.total_cents > 10000`.
Grace's $12 paid order satisfies `o1` and her refunded big order satisfies `o2`.
For a single-valued relation (a forward foreign key) the two spellings are equivalent, which is why the difference goes unnoticed until it bites.

The join also repeats a customer once per matching order, hence `.distinct()`.
`filter(Exists(Order.objects.filter(customer=OuterRef("pk"), status="paid", total_cents__gt=10_000)))` avoids both the duplicates and the `DISTINCT`.

Rule of thumb: conditions about the same related row go in the same `filter()` call.
