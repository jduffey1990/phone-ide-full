A Map holds strong references to its keys.
As long as the Map is reachable, every shape ever passed in stays in memory, a classic leak in long-running servers and single-page apps.

A WeakMap only accepts objects as keys, and its entries do not count as references for the garbage collector.
When nothing else points at a shape, the engine may collect it, and the entry disappears with it.
The price is that a WeakMap cannot be iterated or sized, since its contents depend on when collection runs.
(No test can observe garbage collection, so a Map would pass these checks; the difference is memory over hours, not answers.)

Writing `shape._area` instead mutates someone else's object, and throws when it is frozen.
Check with `has`, not truthiness, or an area of `0` is recomputed every time.

Rule of thumb: WeakMap for metadata about objects you do not own: DOM nodes, request objects, memo caches.
Vue 3 keeps the reactive proxy for each object in exactly this kind of WeakMap.
