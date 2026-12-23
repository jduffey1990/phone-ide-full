`name` is not set per instance by the `Error` constructor.
It lives on `Error.prototype` as `"Error"`, and a subclass's prototype chain reaches it unless something closer defines `name`.
`Error.prototype.toString` builds `name + ": " + message`, and stack traces and most loggers start with the same thing, so every custom error shows up as plain `Error` in the logs.

A class field `name = "NotFoundError"` is assigned on the instance right after `super()` returns, so it shadows the inherited one.
`status` works the same way, giving handlers a structured field to branch on instead of parsing messages.
`override` is a TypeScript keyword that only asks the compiler to confirm the base class has a `name`; it is stripped.

Modern engines get `instanceof` right for subclasses of built-ins.
The old advice about `Object.setPrototypeOf(this, new.target.prototype)` applies only when compiling classes down to ES5.

Rule of thumb: every custom error sets `name`, and carries the data a handler needs as fields, not in the message.
