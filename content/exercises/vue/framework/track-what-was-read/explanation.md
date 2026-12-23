There is no compiler magic in the core of Vue's reactivity: just a global pointer and a getter.

`effect` sets `activeEffect` to its runner, calls `fn`, and puts the old value back when `fn` returns.
While `fn` runs, every `.value` getter it touches sees a non-null `activeEffect` and adds it to that ref's subscriber set.
Outside an effect the pointer is `null`, so plain reads subscribe nothing.

The setter stores the new value and calls every subscriber.
A `Set` matters: an array would hold the same effect twice when it read the ref twice, and run it twice per change.
Restoring the previous pointer, instead of setting `null`, is what lets one effect run inside another.

Vue does the same with a `WeakMap` from object to key to dependency set, so `reactive()` objects can track each property separately.

Rule of thumb: in Vue, a dependency is whatever was read during the last run, nothing more.
That is why a value read only inside a `setTimeout` or after an `await` is not tracked.
