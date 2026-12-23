`obj.hasOwnProperty(key)` first looks up `hasOwnProperty` on `obj` itself.
An object from `Object.create(null)` has no prototype, so the lookup finds nothing and calling `undefined` throws.
An object with its own `hasOwnProperty` key shadows the real one, and you call whatever it put there.

`Object.prototype.hasOwnProperty` is an ordinary function that reads `this`.
`.call(obj, key)` invokes it with `this` set to `obj`, so no lookup on `obj` happens at all.
`apply` is the same with the arguments as an array; `bind` returns a new function with `this` fixed for good.

Rule of thumb: `Object.hasOwn(obj, key)` is the built-in form today, and ESLint's `no-prototype-builtins` exists because of this trap.
The borrowing pattern still shows up wherever a method must run on an object that does not have it, like the old `Array.prototype.slice.call(arguments)`.
