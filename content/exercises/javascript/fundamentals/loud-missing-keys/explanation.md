A Proxy wraps a target object.
Every basic operation on the proxy (get, set, has, delete, ownKeys, and a few more) is routed to the matching handler method if you defined one, and forwarded to the target untouched if you did not.
Only `get` is trapped here, so writes, `in`, and `Object.keys` behave exactly as on the target.

The check is `key in target`, not `target[key] === undefined`: the second cannot tell a missing key from a key that holds `undefined`.
`in` also walks the prototype chain, so inherited methods like `hasOwnProperty` still resolve.
`Reflect.get` performs the default read, passing the receiver so getters see the proxy as `this`.

Rule of thumb: Proxy is how Vue 3's reactivity sees every read and write.
Outside a framework, use it sparingly: every property access pays for the trap.
