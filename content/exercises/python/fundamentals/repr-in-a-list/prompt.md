A `Sku` is a stock keeping unit code.
`print(Sku('AB-12'))` shows `Sku('AB-12')`, but `print([Sku('AB-12')])` shows `[<solution.Sku object at 0x...>]`.

Make a `Sku` display as `Sku('AB-12')` everywhere, in a way that pastes back into Python as the same value, even for a code like `O'NEIL-1`.
