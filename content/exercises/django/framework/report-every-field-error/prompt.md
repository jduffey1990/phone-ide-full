A signup posts a bad email and a bad username.
The user fixes the email, submits again, and only then learns the username is wrong too.

`validate_signup` returns `(cleaned, errors)` for a signup form.
Change it so one call reports every bad field.

- `errors` maps a field name to a list of messages.
- When there are errors, `cleaned` is `{}`.
- When there are none, `errors` is `{}` and `cleaned` holds the normalized values.
