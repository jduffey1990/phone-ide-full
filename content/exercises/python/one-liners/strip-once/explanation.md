`s := line.strip()` evaluates the strip, binds the result to `s`, and is itself an expression whose value is that result.
The filter uses the value for its truth test, and the item expression, which runs after the filter, reads `s`.
`[line.strip() for line in lines if line.strip()]` gives the same output but strips every kept line twice.

The parentheses are required in a comprehension's `if`, and the bound name leaks into the enclosing function scope, not the comprehension's.

Rule of thumb: when the filter and the output need the same computed value, bind it in the filter.
