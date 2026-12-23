Next to every product, this query should show the name of the most expensive product in the same category.
Instead, every row shows its own name.

Fix it without changing the window's sort order.

Columns: `name`, `priciest_in_category`, ordered by `name`.

Tables:

- `products(id, name, category, price_cents)`
