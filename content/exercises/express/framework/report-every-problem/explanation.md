Returning at the first problem turns a form with three mistakes into three round trips: submit, fix one, submit, fix the next.
Each problem is independent, so the validator can check them all, collect the results, and decide once at the end.

`req.body` is `undefined` when no body parser ran or the request had no body, so it defaults to `{}`, which makes every field "missing" instead of a crash.
`value == null` treats `null` the same as absent, which is what JSON clients mean by it.
`typeof` is the right check here because JSON only carries strings, numbers, booleans, null, arrays, and objects.

Rule of thumb: validate at the edge, report everything, and give each problem a machine-readable field name so the client can put the message next to the right input.
Hapi's route `validate` uses Joi, which stops at the first error unless you pass `abortEarly: false`, the same choice in a flag.
