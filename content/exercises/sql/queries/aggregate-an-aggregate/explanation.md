The comparison needs two levels of aggregation: sum per customer, then average those sums.
SQL does not allow `AVG(SUM(...))` in one `SELECT`, because both aggregates would be collapsing the same rows.

The CTE turns the first level into a named, ordinary table with one row per customer.
After that, `AVG(spent_cents)` over `spend` is a plain aggregate, and the main query can use `spend` a second time to filter against it.

The tempting shortcut, averaging `quantity * unit_price_cents` straight from the order lines, gives the average line, a much smaller number, so every customer looks above average.

Postgres inlines a CTE that is used once and materializes one used twice, as here; SQLite decides on its own.
Either way the result is the same.

Rule of thumb: when the sentence has "average of the totals", write the totals as a CTE first.
