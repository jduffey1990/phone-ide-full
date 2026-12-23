`new Promise(executor)` allocates a pending promise and calls `executor` synchronously with two functions that settle it.
Inside, you call the original API and hand it a callback that calls `reject` or `resolve`.
The promise can settle only once, so a misbehaving API that calls back twice cannot flip a result.

The test is on `err`, not on `value`: a count of `0` or an empty string is a successful answer.

This is a bridge, and the bridge is the only place `new Promise` belongs.
Wrapping something that already returns a promise in `new Promise` (the "explicit construction" anti-pattern) adds nothing and tends to lose rejections.

Rule of thumb: promisify at the edge, once, then `await` everywhere.
Node ships this as `util.promisify`, and most Node APIs now have promise versions anyway.
