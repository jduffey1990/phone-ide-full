Python's sort is stable: when two items have equal keys, they come out in the order they went in, and `reverse=True` keeps that guarantee, it does not flip ties.

The first pass puts everyone in name Z to A order.
The second pass sorts by team only, so within a team every player has the same key, and stability leaves them in the name order the first pass produced.
The passes go from least to most significant key, the same way a radix sort works.

For numbers, a single pass with a key like `(team, -score)` is simpler.
The two-pass form is for keys like strings or dates that have no negation.

Rule of thumb: mixed directions on non-numeric keys means sort by the minor key first, then the major key.
