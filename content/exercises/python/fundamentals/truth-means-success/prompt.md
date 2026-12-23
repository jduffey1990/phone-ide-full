Callers write `if result:` to mean "the import succeeded".
`Result` has a length, the number of warnings, so a clean success with no warnings reads as failure.

Make the truth value of a `Result` mean `ok`, and keep `len(result)` as the warning count.
