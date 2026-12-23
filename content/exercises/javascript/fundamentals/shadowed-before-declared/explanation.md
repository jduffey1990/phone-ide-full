Before a function body runs, the engine creates its scope and registers every `let`, `const`, and `class` declared anywhere in it, but leaves them uninitialized.
From the top of the block until the declaration line executes, the name exists and points at an uninitialized slot, and any read throws a ReferenceError.
That stretch is the temporal dead zone.

So the inner `const discount` shadows the outer one for the entire body, including the first line.
Name lookup finds the inner, uninitialized binding and never walks out to the outer scope.

`var` is hoisted too, but initialized to `undefined`, which is worse: the first line would silently compute `NaN`.
Function declarations are hoisted whole, body and all, which is why you can call them above where they are written.

Rule of thumb: one name, one meaning per scope.
A lint rule against shadowing (`no-shadow`) catches exactly this.
