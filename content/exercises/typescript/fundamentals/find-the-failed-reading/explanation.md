IEEE 754 defines NaN as unordered: every comparison with it is false, including `NaN === NaN`.
`indexOf` and `===` use Strict Equality, so `indexOf(NaN)` can never find anything.

JavaScript has four equality algorithms, and the newer APIs picked differently:

- Strict Equality (`===`, `indexOf`, `switch`): NaN is not itself, `0 === -0`
- SameValueZero (`includes`, `Set`, `Map` keys): NaN is itself, `0` and `-0` are the same
- SameValue (`Object.is`): NaN is itself, `0` and `-0` differ
- Loose Equality (`==`): type coercion first

`readings.some(Number.isNaN)` also works.
Avoid the global `isNaN`, which coerces first, so `isNaN("abc")` is `true`.

Rule of thumb: `includes` for membership, `Number.isNaN` for the check itself, and never `=== NaN`.
