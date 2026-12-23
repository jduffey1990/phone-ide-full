The change list runs one query for the page of orders, then calls each `list_display` method once per row while rendering.
`obj.customer` on an unloaded foreign key is a `SELECT` per row, and `obj.items.count()` is a `SELECT COUNT(*)` per row: 200 extra queries on a page of 100.

`list_select_related` adds `JOIN customer` to the page query.
Annotating in `get_queryset` adds `LEFT JOIN order_item ... GROUP BY order.id` with `COUNT(order_item.id)`, so every row arrives with its count.

Sorting is done by the database with `ORDER BY`, so the admin can only sort by something SQL can see.
A method's return value is computed in Python after the query, which is why the column was not sortable.
`@admin.display(ordering="_item_count")` points the column header at the annotation instead.

Rule of thumb: a list column method should only read attributes that the list query already loaded.
