Normalize a US phone number to E.164 form, `+1` followed by ten digits.

Remove every non-digit character first.
Ten digits get `+1` in front.
Eleven digits starting with `1` get a `+`.
Anything else comes back unchanged.

```python
normalize_phone("(555) 123-4567")    # '+15551234567'
normalize_phone("1-555-123-4567")    # '+15551234567'
normalize_phone("12345")             # '12345'
```
