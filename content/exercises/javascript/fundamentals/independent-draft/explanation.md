`{ ...doc }` allocates one new object and copies each own property's value into it.
For `author` and `tags` that value is a reference, so `draft.author` and `doc.author` are the same object.

`JSON.parse(JSON.stringify(doc))` does copy deeply, but by way of text: Dates come back as strings, `undefined` and functions disappear, Maps and Sets become `{}`, and a cycle throws.

`structuredClone` walks the object graph and allocates a new copy of every object it reaches, using the same algorithm `postMessage` uses to send data to a worker.
Dates, Maps, Sets, typed arrays, and even cycles survive.
It throws on functions, and a class instance comes back as a plain object without its prototype.

Rule of thumb: spread for shallow updates where you copy only the path you change (the Vue and Redux style); `structuredClone` when you need a fully independent copy.
