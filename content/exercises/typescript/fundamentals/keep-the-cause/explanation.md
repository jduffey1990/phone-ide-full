`new Error(message, { cause })` stores `cause` as an own property of the new error, holding whatever you pass: the original object, with its own type, message, stack and fields.
Nothing is stringified.
Node's `util.inspect`, browser consoles, and loggers such as pino walk `.cause` and print the whole chain with both stacks.

Interpolating `${err}` instead keeps only `name: message`, drops the stack (where the bug actually is), loses the type so nothing upstream can `instanceof` it, and makes the outer message vary with the inner one, which breaks log grouping and alerts.

Rule of thumb: when you catch to add context, rethrow a new error with a stable message and `{ cause: err }`.
If you have nothing to add, do not catch.
