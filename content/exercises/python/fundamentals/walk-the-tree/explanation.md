Because its body contains `yield`, calling `walk(child)` does not run any of the body.
It returns a generator object, and the stub discards that object on the spot, so the subtree is never visited and no error is raised.

`yield from walk(child)` iterates the child generator and re-yields each of its items to whoever is iterating the parent, and it also forwards `send()` and `throw()`.
Every level of the tree becomes one suspended generator frame stacked on its parent.

Rule of thumb: inside a generator, a bare call to another generator is almost always a bug.
