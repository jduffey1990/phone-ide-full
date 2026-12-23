`as const` freezes the literal types, and `type Role = (typeof Role)[keyof typeof Role]` reads them back as `"admin" | "editor" | "viewer"`.
That union is erased, but the object it came from is a real value, so `Object.values(Role)` gives the runtime list from the same single source.

The tempting check is `text in Role`.
`in` asks about keys, so it accepts `"Admin"` and rejects `"admin"`, and it walks the prototype chain, so `"toString"` and `"constructor"` pass too.

Compared with an `enum`, the const object keeps values as plain strings, has no reverse mapping, and is a normal object you can iterate, which is why many codebases prefer it.

Rule of thumb: define the allowed values once as a const object (or array), derive the type from it, and validate against its values.
