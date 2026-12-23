A Result is a discriminated union: `ok` is a literal `true` or `false`, and checking it narrows the object to one branch.
Inside `if (!result.ok)` the compiler knows `result` is `{ ok: false; error: string }`, which is also a valid `Result<T[]>` because the failure branch does not mention `T`.
That is why you can return it as is, with no rewrapping.

At runtime the loop stops at the first failure, so later results are not even looked at, the same short-circuit you get from a `throw` but as a value the caller must handle.
`every` plus `map` would also work but walks the list twice and needs a cast to get the values out.

Rule of thumb: when a function can fail in an expected way, return a Result and let the tag drive both the control flow and the types.
