`COUNT(*)` counts rows and never looks inside them.
`COUNT(email)` evaluates `email` on each row and counts the ones that are not `NULL`, so Linus, who has no email, is skipped.
`COUNT(DISTINCT city)` drops `NULL`s, then counts the different values that are left: Denver appears twice but counts once, and Dana's missing city counts zero times.

So the argument to `COUNT` is not decoration: it is the question being asked.

Rule of thumb: `COUNT(*)` for "how many rows", `COUNT(col)` for "how many have a value", `COUNT(DISTINCT col)` for "how many different values".
