A double has 53 bits of precision.
Up to 2^53 (9007199254740992) every integer has an exact representation; above it the gap between neighbouring doubles is 2, then 4, and keeps doubling.
`Number("9007199254740993")` rounds to ...992 before your code ever sees it, and adding 1 rounds right back to ...992.

`BigInt` is an arbitrary-precision integer.
`BigInt("9007199254740993")` keeps every digit, `+ 1n` is exact, and `String()` prints them all.
BigInt and number do not mix (`1n + 1` throws a TypeError), so every conversion is explicit.

Rule of thumb: ids from a Postgres `bigint` column stay strings in JSON, and become BigInt only where you do math on them.
`Number.isSafeInteger(n)` tells you whether a number is still exact.
