`LineItem('tea', 3)` should have `qty == 3`, and `LineItem('tea')` should default to 1.
`TAX_RATE` is one rate shared by every line: it must not be a constructor argument.

Right now `LineItem('tea', 3)` raises `TypeError`. Fix the class body.
