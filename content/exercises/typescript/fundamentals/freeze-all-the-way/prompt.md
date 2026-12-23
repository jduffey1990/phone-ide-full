Freeze `obj` and every object and array reachable inside it, then return it.

After `deepFreeze(config)`, both `config.port = 1` and `config.db.host = "x"` throw, and so does `config.db.replicas.push("y")`.

Some configs point back at themselves; those must work too.
