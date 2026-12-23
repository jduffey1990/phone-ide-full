`deepFreeze(obj)` freezes `obj` and every object or array inside it, at any depth, and returns `obj`.

After `const cfg = deepFreeze({ db: { hosts: ["a"] } })`, each of these throws:

- `cfg.db = null`
- `cfg.db.port = 1`
- `cfg.db.hosts.push("b")`
