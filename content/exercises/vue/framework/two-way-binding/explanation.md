`v-model="score"` on a component compiles to `:modelValue="score"` and `@update:modelValue="v => (score = v)"`.

`defineModel` (Vue 3.4 and later) is a macro that declares both halves, the `modelValue` prop and the `update:modelValue` event, and returns a ref built on them.
Reading `rating.value` reads the prop.
Assigning `rating.value = 3` emits `update:modelValue` with `3`; the parent assigns `score`, the new prop comes down, and the ref reads it.
In the template, `rating = n` is that same assignment, since template refs are unwrapped.

Before 3.4 you wrote the pair by hand: `defineProps(["modelValue"])`, `defineEmits(["update:modelValue"])`, and `emit("update:modelValue", n)` on click.

`<StarRating v-model:rating="score" />` is the named form, matched by `defineModel("rating")`, and it lets one component take several models.

One sharp edge: the `default` applies only inside the child.
If the parent's `score` starts as `undefined`, the child shows `0` while the parent still holds `undefined` until the first click.

Rule of thumb: a model ref is not local state; every write is a request to the parent.
