`parseVersion(text)` reads a version like `"v1.22.3"` into `{ major: 1, minor: 22, patch: 3 }`, with numbers, not strings.

The leading `v` is optional, anything after the patch number (like `-beta.2`) is ignored, and text that does not start with a version gives `null`.
