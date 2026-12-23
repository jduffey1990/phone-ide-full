`Money` is an amount in whole cents, and `Money.parse('USD 12.50')` builds one from text.
`Fee` subclasses `Money`, but `Fee.parse('USD 1.00')` returns a plain `Money`, so Fee's methods are missing.

Make `parse` return an instance of whichever class it was called on.
