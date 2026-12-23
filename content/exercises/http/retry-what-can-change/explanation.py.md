The real `fetch_json` raises on an error status instead of returning it, which is why `real_get` adapts it into a plain `Response` value.
Keeping the retry policy on plain values, with `get` and `sleep` passed in, makes it testable with no network and no waiting.
