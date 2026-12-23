A JSON response is untyped: any key can be missing, null, or a different type than the docs say.
If the raw value travels into the app, the failure shows up far away, as a crash on a missing `city` or a comparison that is quietly wrong because the id is text, with no hint about which response was bad.

Parsing at the boundary moves every check to one place, right after the request, and gives the rest of the code a user whose fields are guaranteed.
An error naming `address.city` points straight at the problem in the payload.

Building the result field by field does a second job: it names exactly what you take.
Whatever else the API sends, today or in a later version, stays out, and its field names and nesting never leak past this function.
When the API changes shape, one function changes.

A null `address` is the case to watch.
Reaching through it for `city` fails with the language's own error about null, which names neither the field nor the payload, so check the container before its contents.

Rule of thumb: one parse function per external shape, called right where the data enters, and never pass the raw response further.
Schema libraries do this with declarations; the shape of the work is the same.
