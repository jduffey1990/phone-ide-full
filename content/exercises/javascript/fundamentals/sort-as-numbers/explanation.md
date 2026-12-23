With no comparator, the spec's default converts both items to strings and compares them code unit by code unit.
`"10" < "9"` because `"1"` comes before `"9"`, and `"-1" < "-2"` because `"1"` comes before `"2"`.

A comparator returns a negative number to put `a` first, a positive one to put `b` first, and zero for a tie.
`a - b` does exactly that for numbers.
Sort has been stable since ES2019, so ties keep their input order.

`sort` reorders the array in place and returns the same array; `toSorted` returns a sorted copy.

Rule of thumb: always pass a comparator unless the items are strings.
For strings meant for people, use `localeCompare`.
