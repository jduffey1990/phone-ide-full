The computed owns a lazy effect around `getter`, a `cached` value, and a `dirty` flag that starts `true`.

Reading `.value` while dirty calls the runner, which tracks whatever `getter` reads and returns the result, then clears the flag.
Reading again while clean returns `cached` without running anything.

When a ref the getter read changes, `trigger` finds the computed's runner and calls its `scheduler` instead of rerunning it.
The scheduler does no work: it sets `dirty` and passes the news on to the computed's own subscribers, the effects that read `.value`.
Those effects rerun, read `.value`, and only then is `getter` called, once, however many changes happened in between.

The `if (dirty) return` guard keeps a burst of changes from notifying the same readers over and over.

Vue's real `computed` adds one refinement: if the recomputed value is `===` the old one, readers are not rerun.

Rule of thumb: a computed is free until something reads it, so derive with `computed` rather than keeping a copy in sync with `watch`.
