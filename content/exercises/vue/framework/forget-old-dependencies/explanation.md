Subscriptions now go both ways.
A ref holds the set of effects that read it, and each effect holds `deps`: the subscriber sets it was added to.

At the start of every run the effect removes itself from each of those sets and empties `deps`.
Then `fn` runs and the getters it touches add it back, so the subscriptions match exactly what this run read.
After `showA` turns false, the run reads `showA` and `b`, never `a`, so `a`'s set no longer contains the effect.

The setter loops over a copy, `[...subscribers]`.
Without the copy, a running effect deletes itself and re-adds itself to the very set being iterated, and a `Set` iterator visits re-added entries, so the loop never ends.

Vue 3.4 and later avoid the delete-and-re-add churn with version counters on each dependency, but the contract is the same.

Rule of thumb: conditional reads inside `computed` or `watchEffect` are fine, because the dependency list is rebuilt on every run.
