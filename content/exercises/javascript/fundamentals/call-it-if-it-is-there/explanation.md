`a?.b` evaluates `a`; if it is `null` or `undefined`, the whole chain it starts (every `.x`, `[k]`, and `(args)` after it) is skipped and the expression is `undefined`.
Nothing to the right runs, not even the evaluation of the call's arguments.

`f?.()` checks `f` itself before calling it.
So `hooks?.onSave?.(doc)` covers both cases: no hooks, and hooks with no `onSave`.

It does not guard against a value that is present but not a function: with `onSave: 5`, the call still throws a TypeError, which is what you want.

Rule of thumb: `?.` where absence is legitimate, plain `.` where absence would be a bug you want to see.
