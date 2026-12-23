`Money` stores an amount as whole cents in a `BigInt`, and `JSON.stringify` throws when it meets a `BigInt`.
Its `toString` is provided and gives dollars and cents: `1999n` is `"19.99"`, and `5n` is `"0.05"`.

Make every `Money`, wherever it is nested, turn into its decimal string in JSON:

`JSON.stringify({ total: new Money(1999n) })` is `'{"total":"19.99"}'`.
