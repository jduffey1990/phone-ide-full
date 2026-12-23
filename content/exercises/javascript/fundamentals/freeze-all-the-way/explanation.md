`Object.freeze` marks the object non-extensible and each of its own properties non-writable and non-configurable.
That is all it touches.
`cfg.db` can no longer be reassigned, but the object it points at is a separate object with its own flags, still writable.

In strict code (modules, classes, and this editor) a write to a frozen property throws a TypeError.
In sloppy scripts it is silently ignored, which is how frozen-config bugs hide.

Recursing over `Object.values` freezes every reachable object.
Check for `null` first, since `typeof null` is `"object"`.

Rule of thumb: freeze is shallow.
TypeScript's `readonly` and `as const` are compile-time only and freeze nothing at runtime.
