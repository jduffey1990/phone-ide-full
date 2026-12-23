`res.body` is a `ReadableStream`.
`res.json()` and `res.text()` both read that stream to the end, and a stream can be consumed once: the response is marked used, and any second read rejects with a TypeError.

So "try `json()`, fall back to `text()`" fails exactly on the case it was written for.
`json()` has already drained the body before discovering it is HTML, and the fallback throws "already consumed" instead of producing your message.

Read once with `text()`, which never fails on content, then parse the string yourself inside a `try`.
The parse can fail as often as it likes; the text is still in a variable.
(`res.clone()` before reading is the other way out, at the cost of buffering the body twice.)

Rule of thumb: for bodies you are not sure about (error responses above all), `text()` first, `JSON.parse` second.
