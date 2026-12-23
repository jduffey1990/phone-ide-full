`readonly` and `as const` exist only for the compiler; after stripping, the object is as mutable as any other.

`Object.freeze(obj)` is the runtime tool, and it is shallow: it marks the object non-extensible and makes each own property non-writable and non-configurable.
A property whose value is another object is now a fixed reference, but the object it points at is untouched, so `config.db.host = "x"` still succeeds.
In strict mode, writes to a frozen property throw a TypeError; in sloppy mode they fail silently, which is worse.

So the freeze has to recurse into every value that is an object.
Freezing before recursing, and stopping at anything already frozen, handles cycles: when the walk comes back around to `node`, it is already frozen and the recursion ends instead of overflowing the stack.

Rule of thumb: types for intent, `Object.freeze` at the boundary when a shared object must not change, and remember it is one level deep.
