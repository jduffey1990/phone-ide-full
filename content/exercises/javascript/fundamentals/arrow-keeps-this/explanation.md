A `function` expression gets its `this` at call time.
`schedule` calls it plainly, class bodies are always strict, so `this` is `undefined` and `this.count++` throws.

An arrow function does not bind `this` at all.
Inside it, `this` is resolved lexically, like any other variable: the engine walks out to the enclosing function, `start`, where `this` is the ticker.
Because nothing is bound, `call`, `apply`, and `bind` cannot change it either, which is what the second test shows.

Rule of thumb: arrows for callbacks written inside methods; `function` or method syntax when the function itself is the method.
