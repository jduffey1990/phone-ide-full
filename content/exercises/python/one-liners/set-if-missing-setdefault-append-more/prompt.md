`set_if_missing(d, key, default)`: d[key] stays if present, else becomes default; return the value now at d[key]

`setdefault_append(d, key, val)`: append val to the list at d[key], creating it if missing; one line, mutate

`update_with(d, other)`: merge other into d, mutate, return None
