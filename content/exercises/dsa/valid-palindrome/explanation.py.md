`str.isalnum()` is true for any Unicode letter or digit, which is wider than a to z and 0 to 9, but agrees with it on ASCII input.
In a regular expression `\w` also matches the underscore, so it is not the same as "letter or digit".
