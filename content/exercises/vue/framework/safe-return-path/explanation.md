The browser does not navigate to your string; it parses it as a URL relative to the current page, and that parser is generous.
`//evil.example` is a protocol-relative URL, so it keeps the scheme and replaces the host.
For `http` and `https`, the WHATWG parser treats `\` as `/`, and it silently strips tabs and newlines, so `/\evil.example` and `/<tab>/evil.example` both become `//evil.example`.

String checks chase these cases one at a time.
Parsing with `new URL(target, base)` uses the same rules the browser will, so comparing the resulting `origin` with the base origin settles it.
`app.invalid` is a reserved name that can never be a real host.
Returning `pathname + search + hash` from the parsed URL, rather than the raw input, means you navigate to exactly what you checked.

With Vue Router, pass the result to `router.push`; a string that is not a path would otherwise be resolved against the router's history.

Rule of thumb: validate URLs by parsing them, then compare the parsed parts.
