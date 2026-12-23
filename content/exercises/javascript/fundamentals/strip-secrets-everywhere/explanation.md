`JSON.stringify` walks the value depth first.
For every property, and every array element (with its index as the key), it first calls the value's `toJSON` if it has one, then calls your replacer with the key and the value, with `this` set to the object holding it.
Whatever the replacer returns is serialized in place of the value.
Returning `undefined` (or a function or symbol) means the key is left out of an object; inside an array it becomes `null`, because positions must be kept.

The very first call has the key `""` and the whole value, so a replacer must pass that through unchanged.

Rule of thumb: a replacer for rules that cut across every type (secrets, BigInt to string); `toJSON` when a type owns its own JSON form.
For logs, pino's `redact` option does the same by path.
