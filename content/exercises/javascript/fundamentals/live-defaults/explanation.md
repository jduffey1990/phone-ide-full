Every object has an internal link to another object, its prototype.
A property read checks the object's own properties, then follows the link and checks there, and so on until it finds the key or reaches `null`.

A write does not walk.
`settings.theme = "light"` creates or updates an own property on `settings`, which from then on shadows the default.
The exceptions are a setter or a non-writable property found up the chain, which intercept the write.

`Object.create(proto)` allocates an empty object whose link points at `proto`.
Nothing is copied, so a later change to `defaults` is visible, and `Object.keys` sees nothing until you set something.
Spread copies the own properties as they are at that instant.

Rule of thumb: copy when you want a snapshot, delegate when you want a live fallback.
Classes use the same link: methods live on `Class.prototype` and every instance delegates to it.
