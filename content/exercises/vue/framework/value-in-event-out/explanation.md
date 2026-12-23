`v-model="selected"` on a component compiles to two bindings: `:modelValue="selected"` and `@update:modelValue="v => selected = v"`.
The parent owns the data.
The child gets the current value as a prop and asks for a change by emitting the next value.

The emitted array must be new.
`push` on `props.modelValue` reaches into the parent's array.
Vue does not stop it, because props are only read-only at the top level, and it can even look like it works.
But the parent's data now changes without an event, and the emit hands back the same array, so a watcher comparing old and new sees no difference.
`filter` and the spread both allocate a fresh array.

Read `props.modelValue` at the moment of use.
In a real component `props` is a reactive proxy, and the parent's update replaces the value on it; a `const { modelValue } = props` taken once at setup keeps the first array forever.

`defineModel()` in Vue 3.4 and later wraps exactly this pair in a ref: reading `.value` reads the prop, assigning emits the event, and you still assign a new array rather than pushing into it.

Rule of thumb: props are read-only inputs, events are requests; the parent decides.
