A method is a plain function stored on the prototype.
`this` is not stored with it; it is set at each call from the shape of the call expression: in `c.increment()` the engine passes `c` as `this` because the function was read off `c` in the same expression.

`forEach(c.increment)` reads the function and passes it along by itself.
Later `forEach` calls it as a bare function, and in strict mode (all class bodies and modules) a bare call gets `this === undefined`, so `this.count++` throws.

An arrow function has no `this` of its own; it uses the `this` of the scope it was created in.
As a class field, the arrow is created inside the constructor, once per instance, where `this` is the new object, so it stays attached wherever it goes.
The cost is one function per instance instead of one shared on the prototype; `this.increment = this.increment.bind(this)` in the constructor has the same tradeoff.

Rule of thumb: arrow fields for methods you hand to event handlers and callbacks; plain methods for everything else.
