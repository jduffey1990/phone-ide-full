Django's `Form.full_clean()` loops over every field, calls its `clean()`, and catches the `ValidationError` each one raises, storing it under that field's name in `form.errors`.
Only after the loop does `form.clean()` run for cross-field rules, and `is_valid()` is just "the errors dict is empty".
DRF serializers work the same way: `to_internal_value` collects a dict of errors and raises once, at the end.

Returning on the first failure is the same shape as raising inside the loop: the later fields never get looked at.
The response is correct but incomplete, and the user pays for it with one round trip per mistake.

The cleaned data is built field by field from known keys, which is also why `is_staff` never sneaks through.

Rule of thumb: in validation, accumulate inside the loop and decide after it.
