With no comparator, `sort` converts every element to a string and compares UTF-16 code units.
`"1"` (0x31) is less than `"2"` (0x32), so `"file10"` beats `"file2"` at the fifth character, and every uppercase letter (0x41 to 0x5A) sorts before every lowercase one.

`Intl.Collator` compares with the locale's collation rules instead.
`numeric: true` makes it read each run of digits as one number, and `sensitivity: "base"` makes `a` and `A` compare equal so case stops deciding the order.
`collator.compare` is a bound function, so it can be passed straight to `sort`.

`a.localeCompare(b, "en", options)` does the same thing, but builds a new collator on every call, which adds up on big lists.

Rule of thumb: strings a human will scan get a collator, never the default sort.
