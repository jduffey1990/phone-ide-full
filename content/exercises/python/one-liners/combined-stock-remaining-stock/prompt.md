`combined_stock`: Add the two inventories item by item: {'tea': 2} and {'tea': 3, 'oil': 4} -> {'tea': 5, 'oil': 4}. No loop.

`remaining_stock`: Take sold away from stock item by item. Items that reach zero or below are left out entirely. No loop.
