Return the price from `fetch_price(item)`, or `default` if it takes longer than `seconds`.

A fetch that fails for any other reason is a real problem and must still raise.
A fetch that runs too long must be stopped, not left running in the background.
