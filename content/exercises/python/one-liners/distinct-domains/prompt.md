Return the set of mail domains, lowercased.
The part before the last `@` may itself contain `@`, as in `'"a@b"@example.com'`.

`['ann@Example.com', 'bo@example.com']` gives `{'example.com'}`.

One line.
