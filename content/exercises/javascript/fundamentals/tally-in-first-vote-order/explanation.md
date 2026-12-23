For ordinary objects the spec fixes the order that `Object.keys`, `Object.entries`, `for...in`, and `JSON.stringify` use:

1. Every integer-like key (a canonical array index such as `"4"` or `"30"`, but not `"04"` or `"b7"`), in ascending numeric order.
2. Then the other string keys, in insertion order.
3. Then symbols, in insertion order.

Engines store index-like keys apart from named ones (V8 calls them elements and properties), and the order reflects that.

A Map keeps one insertion-ordered list of entries for any key type, with no special cases, and spreading it gives `[key, value]` pairs directly.

Rule of thumb: Map for dynamic keys (ids, user input, counts); plain objects for records with fixed, known field names.
