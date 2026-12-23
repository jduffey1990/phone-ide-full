`get fahrenheit()` and `set fahrenheit(v)` define one accessor property on `Temperature.prototype`, not a data slot on each instance.
Reading `t.fahrenheit` finds the accessor through the prototype chain and calls the getter with `this` set to `t`; assigning calls the setter.
Nothing is cached, so the value is always computed from the current `celsius`.

Storing both numbers as fields works until someone writes one and not the other, and then they disagree forever.

Because the accessor lives on the prototype, `Object.keys`, spread, and `JSON.stringify` do not see it.
If a computed value must appear in JSON, add a `toJSON` method or build the plain object explicitly.

Rule of thumb: store the minimum, derive the rest with getters, and keep getters cheap and free of side effects.
