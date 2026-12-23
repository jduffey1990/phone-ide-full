Rank products by price, most expensive first.
Products with the same price share a rank, and the next price gets the very next number.

So if two products tie at rank 5, the next one is rank 6.

Columns: `name`, `price_rank`, ordered by `price_rank`, then `name`.

Tables:

- `products(id, name, category, price_cents)`
