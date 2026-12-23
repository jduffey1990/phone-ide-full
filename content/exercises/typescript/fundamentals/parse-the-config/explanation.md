`input as Config` compiles to nothing.
The object flows on exactly as it arrived: a string port, a stray password field, or `null`, now wearing a type that says otherwise.
The failure shows up later, somewhere like `port + 1` producing `"54321"`.

A parser does the opposite: each `typeof` check narrows one field from `unknown` to a real type, and the return statement builds a new object from just those narrowed locals.
Extra fields cannot leak through because they were never copied, and a field like `debug: "false"` (a truthy string) is caught instead of quietly meaning `true`.
`typeof input !== "object" || input === null` is the standard object test, because `typeof null` is `"object"`.

Rule of thumb: data from the network, disk, or `JSON.parse` is `unknown` until a function like this says otherwise.
Libraries like zod generate exactly this code from a schema.
