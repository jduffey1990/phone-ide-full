`promisify(fn)` takes a function whose last argument is a Node-style callback, `(err, value) => ...`, and returns a version that returns a promise instead.

```js
const readConfigAsync = promisify(readConfig)
await readConfigAsync("app")   // the value readConfig passed to its callback
```

When the callback gets an error, the promise rejects with it.
