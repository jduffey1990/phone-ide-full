Check the type first, because `.strip()` on a number would raise.
Normalizing before matching means the regex only has to describe the lowercase form.
The regex is deliberately basic: it catches obvious junk, and a confirmation email is still the real validation.
