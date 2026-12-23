This is the answer to "Track what was read": `ref(value)` is a box around one value, and `effect(fn)` runs `fn` now and again whenever a ref it read changes.
It has a bug when an effect reads different refs on different runs:

```js
const showA = ref(true)
effect(() => log(showA.value ? a.value : b.value))
showA.value = false   // now reads b
a.value = "x"         // still reruns the effect
```

Make an effect depend only on the refs it read during its latest run.
