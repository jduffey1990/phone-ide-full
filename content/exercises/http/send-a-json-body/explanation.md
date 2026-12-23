`fetch` does not serialize for you.
It accepts a string, a `FormData`, a `URLSearchParams`, a `Blob`, an `ArrayBuffer` or a stream as `body`, and sends it as is.
Anything else is converted with `String()`, so a plain object goes over the wire as the 15 characters `[object Object]`.

`JSON.stringify(todo)` makes the body real JSON text, but a string body still goes out labeled `text/plain;charset=UTF-8`.
Servers pick a body parser by `Content-Type`, and a JSON parser skips a `text/plain` body, so the handler sees an empty or raw payload.
That is exactly what this API does: without the header it answers `201` with only `{ "id": 201 }`.

So it takes both: serialize, and say what you serialized.

Rule of thumb: a JSON request is always the trio `method`, `Content-Type: application/json`, `JSON.stringify(body)`; wrap it once in a helper and stop writing it by hand.
Client libraries that do all three for you are why the habit fades.
