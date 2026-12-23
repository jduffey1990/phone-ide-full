`string & { readonly __brand: "UserId" }` describes a value no string actually has: there is no `__brand` property, and after stripping there is no type at all.
What the brand buys is that a plain `string` is not assignable to `UserId`, so the only way to get one is through a function that casts.
That makes this function the single door, and whatever it checks is the whole guarantee: the value is still an ordinary string, with zero runtime cost.

The check itself has to match the whole string.
`/u_[a-z0-9]{6}/` finds a match inside `"xu_ab12cd7"`, which is why the pattern needs both `^` and `$`.

Rule of thumb: brand values that look alike but must not mix (user ids and order ids, cents and dollars), and keep the cast inside one validating constructor.
