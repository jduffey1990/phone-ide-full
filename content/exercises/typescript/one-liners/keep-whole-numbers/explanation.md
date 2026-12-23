`flatMap` calls your function on each element, then splices whatever array it returns into the result, one level deep.
An empty array contributes nothing and a one-element array contributes that element, so one callback both filters and maps.

The order of operations is the point here.
`Number("")` is `0`, `Number("1e3")` is `1000`, and `Number("4.5")` is `4.5`: once you convert, the information you need to reject them is gone.
A `.map(Number).filter(...)` chain has to filter numbers, and `filter(Boolean)` on top of that would also throw away the real `0`.
Testing the string first and converting only the keepers avoids both traps.

Rule of thumb: validate the raw input, then convert.
Reach for `flatMap` with `[]` or `[x]` when the keep decision and the conversion want to share one look at the element.
