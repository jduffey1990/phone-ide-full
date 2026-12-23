`get` and `set` in a class body define one accessor property on `Temperature.prototype`.
An accessor has no value slot, only two functions.
Reading `t.fahrenheit` finds the accessor on the prototype and calls the getter with `this` set to `t`; assigning calls the setter.

So nothing is stored for fahrenheit, and it can never disagree with celsius.
A field computed in the constructor is a snapshot: change celsius later and it is stale.

Rule of thumb: store one canonical value and derive the rest with getters.
Vue's `computed` is this idea with caching added.
