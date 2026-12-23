The grammar has two different `if`s.
`[c for c in counts if c > 0]` puts a filter clause after the loop: items that fail it never reach the expression, so the list gets shorter.
`[c if c > 0 else 0 for c in counts]` has a conditional expression as the item expression: every item produces exactly one output.
A conditional expression must have an `else`, which is why the trailing filter form cannot take one.

`max(c, 0)` is the same transform written as a call.

Rule of thumb: drop items with a trailing `if`, change items with `x if cond else y` up front.
