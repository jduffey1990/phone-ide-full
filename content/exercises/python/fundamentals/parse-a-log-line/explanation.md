`str.split()` with no separator splits on runs of whitespace, and with `maxsplit=4` it stops after four cuts.
Everything after the fourth cut, starting at its first non-space character, is returned as the fifth piece without being scanned further, so inner spacing and `[` `]` survive.

Unpacking into five names doubles as validation: a line with fewer than five fields raises `ValueError` right there.
`module.strip("[]")` removes any `[` or `]` from the ends of that one field only.

Rule of thumb: when the last field is free text, cap the split count at the number of fixed fields.
