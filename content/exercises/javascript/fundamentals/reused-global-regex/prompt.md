`validCodes(list)` keeps the strings that are valid codes: three capital letters then three digits, like `"ABC123"`.

Right now some valid codes get dropped.

`validCodes(["ABC123", "XYZ789", "abc123"])` is `["ABC123", "XYZ789"]`.
