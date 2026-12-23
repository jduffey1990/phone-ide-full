There are four ways to call a function, and each sets `this` differently:

- `obj.method()`: `this` is `obj`.
- `fn()`: `this` is `undefined` in strict code (modules, classes, this editor), the global object in old sloppy scripts.
- `new Fn()`: `this` is a freshly allocated object.
- `fn.call(x)`, `fn.apply(x)`, `fn.bind(x)`: `this` is `x`.

`counter.add` on its own is just a property read.
It produces the function value, which carries no memory of the object it was read from.
`forEach` then calls it in the plain form, so `this` is `undefined` and `this.total` throws a TypeError.

Keep the call in method form, `(n) => counter.add(n)`, or pass `counter.add.bind(counter)`.

Rule of thumb: when you hand a method to someone else, hand over an arrow or a bound function, never the bare property.
