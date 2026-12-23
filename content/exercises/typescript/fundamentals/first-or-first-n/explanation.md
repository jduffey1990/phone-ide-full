The two signatures above the implementation exist only for the type checker.
After stripping, there is one function, and it receives `n` as either a number or `undefined` (a missing argument reads as `undefined`).

So the runtime branch has to ask exactly the question the overloads distinguish: was `n` passed?
`if (n)` asks a different question, and `0` answers it wrong, returning `7` to a caller whose types promise an array.
That bug type-checks fine, because the implementation signature `T | T[] | undefined` covers both.

Rule of thumb: in an overload implementation, test for the argument's presence with `=== undefined` (or `arguments.length`), never with truthiness.
