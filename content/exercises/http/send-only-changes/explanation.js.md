Reading a key that is not there gives `undefined`, and `undefined !== null` is true, so a new field set to `null` already counts as changed without a sentinel.
`undefined` itself never needs sending: `JSON.stringify` leaves such a property out of the body.

`!==` compares objects and arrays by identity, so this only works for flat fields; nested values need a deep comparison.
