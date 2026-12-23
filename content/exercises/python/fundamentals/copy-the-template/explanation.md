A dict stores references to its values, not the values themselves.
`dict(TEMPLATE)` allocates a new dict and copies those references, so `order["lines"]` and `TEMPLATE["lines"]` are the same list object.
Rebinding a key on the copy is safe, mutating a nested value is not.

`copy.deepcopy` walks the structure recursively and copies every container it finds, keeping a memo so shared or cyclic references are copied once.
Immutable leaves like strings and `None` are reused because they cannot change.

Rule of thumb: `dict(x)`, `x.copy()`, `x[:]` and `{**x}` are all shallow.
For nested mutable data, deep copy, or build the fresh structure in a function.
