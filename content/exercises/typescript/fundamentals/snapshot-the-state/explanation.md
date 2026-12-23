Spread copies only the top level: the new object's `draft`, `tags` and `savedAt` are the same objects as the original's, so editing `copy.draft.title` edits both.

`JSON.stringify` walks deeply but only knows JSON's types.
A `Date` becomes its ISO string (through `toJSON`) and comes back as a string; a `Set` or `Map` has no enumerable own properties and comes back as `{}`; `undefined` fields vanish; `NaN` and `Infinity` become `null`.

`structuredClone` uses the same algorithm as `postMessage`: it walks the whole graph, recreates Dates, Maps, Sets, typed arrays, and RegExps as their real types, and preserves shared references and cycles within the copy.
It throws on functions and DOM nodes, and class instances come back as plain objects without their prototype.

Rule of thumb: `structuredClone` for a true deep copy of data, spread for a shallow update, and JSON only when the data is already plain JSON.
