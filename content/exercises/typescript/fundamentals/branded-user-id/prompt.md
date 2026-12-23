A `UserId` is `u_` followed by exactly 6 lowercase letters or digits, like `u_ab12cd`.

Return the text as a `UserId` when it fits, and throw an `Error` when it does not.

- `"u_ab12cd"` is fine
- `"u_AB12CD"`, `"u_ab12cd7"`, `"xu_ab12cd"` and `" u_ab12cd"` all throw
