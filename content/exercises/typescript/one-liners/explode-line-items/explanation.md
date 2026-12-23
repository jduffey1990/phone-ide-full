`map` returns exactly one output per input, so mapping each order to its rows gives an array of arrays: `[[row, row], [], [row]]`.
`flatMap` runs the same callback and then concatenates the returned arrays, one level deep, into a single new array.
The empty array from order 2 simply adds nothing.

Only one level is flattened, which is what you want here: the row objects stay intact and nothing deeper gets unpacked.

Rule of thumb: when one input becomes "some number of" outputs, reach for `flatMap` instead of `map` followed by `flat()`.
