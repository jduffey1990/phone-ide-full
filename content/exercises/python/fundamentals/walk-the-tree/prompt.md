`walk(category)` should yield the name of a category and every category below it, depth first, parent before children.
It only ever yields the top name.

`{'name': 'shop', 'children': [{'name': 'tea'}, {'name': 'mugs'}]}` yields `'shop'`, `'tea'`, `'mugs'`.
