`combined_stock`: collections.Counter(a) + collections.Counter(b)
`remaining_stock`: collections.Counter(stock) - collections.Counter(sold)  (subtraction drops anything at zero or below)
