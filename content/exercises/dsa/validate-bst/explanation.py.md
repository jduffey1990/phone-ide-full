`float("-inf")` and `float("inf")` compare correctly with any int, so they work as the starting bounds.
A chained comparison, `low < root.val < high`, checks both ends in one expression.
