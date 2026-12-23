`split_on_whitespace(s)`: "a  b\nc" -> ["a", "b", "c"]

`split_on_comma(s)`: "a,b,,c" -> ["a", "b", "", "c"]

`split_once(s)`: "key: a: b" -> ["key", " a: b"] (split on ":" at most once)
