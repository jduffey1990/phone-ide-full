Parse a monetary value and return it as a float.

Strings may carry a `$` and thousands commas, and may have spaces around them: `"$1,234.56"` becomes `1234.56`.
Numbers pass through as floats.
Anything that cannot be parsed returns `None` instead of raising.
