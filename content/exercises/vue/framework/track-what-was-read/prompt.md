Build the smallest possible reactive system: `ref` and `effect`.

- `effect(fn)` runs `fn` right away, and runs it again every time a ref that `fn` read changes.
- `ref(value)` returns an object whose `.value` can be read and set.

```js
const count = ref(1)
effect(() => console.log(count.value))   // logs 1
count.value = 2                          // logs 2
```

An effect must rerun only for refs it actually read, and only once per change, however many times it read that ref.
