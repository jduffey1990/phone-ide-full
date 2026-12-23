`URLSearchParams` is the builder: `append` stores the raw strings, and encoding happens when it is turned into text.
It does not skip missing values: `new URLSearchParams({ sort: null })` sends the text `sort=null`, and `undefined` goes out as `sort=undefined`.

Test with `value === null || value === undefined` (or `value == null`, the one accepted use of loose equality), never `!value`.
