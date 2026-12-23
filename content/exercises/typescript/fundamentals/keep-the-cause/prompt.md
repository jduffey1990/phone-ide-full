`parseSettings` returns the parsed settings.

When the settings text is not valid JSON, throw a new `Error` with exactly the message `settings unavailable for <userId>`.

The original parse error must stay reachable from it, as the same object, so a log can show both.
