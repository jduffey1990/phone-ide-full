Validate an email address with a basic regex and return it cleaned.

Non-strings return `None`.
Strip whitespace and lowercase it first.
If it looks like `name@domain.tld` (a basic regex is fine, it does not need to be perfect), return the cleaned address.
Otherwise return `None`.

```python
validate_email("  User@EXAMPLE.COM ")   # 'user@example.com'
validate_email("not-an-email")         # None
```
