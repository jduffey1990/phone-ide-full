Return a copy of the patch without the fields that are `null` or `undefined`.

`0`, `""` and `false` are real values and stay.

`{ name: "ann", nick: null, age: 0, bio: "", admin: false, email: undefined }` gives `{ name: "ann", age: 0, bio: "", admin: false }`.

One line.
