A negative slice start is turned into `len + start` before slicing.
`-n` when `n` is 0 is just `0`, there is no negative zero for ints, so `lines[-0:]` is `lines[0:]`, the whole list.

Counting from the front avoids the trap: `len(lines) - n` is the first index to keep.
That goes negative when `n` is larger than the list, and a negative start would count from the end again, so `max(..., 0)` pins it to the front.
`lines[-n:] if n else []` is the other honest spelling.

Rule of thumb: `xs[-n:]` is only safe when you know `n > 0`.
