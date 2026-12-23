The two codes ask the client for different things.
`401 Unauthorized` (badly named; it means unauthenticated) says "I do not know who you are": the client should log in or refresh its token and try again, and a good client does that automatically on 401.
`403 Forbidden` says "I know who you are, and you may not do this": retrying with the same credentials is pointless, and the client should show a permission message.

Folding both into 403 makes an expired session look like a permission problem, so the client never refreshes and the user sees "forbidden" for something a re-login would fix.

Rule of thumb: authentication failures are 401, authorization failures are 403.
When even confirming that a resource exists would leak something, answer 404 instead of 403, as GitHub does for private repositories.
In Hapi, route `auth.access.scope` performs this check and answers 403 on a scope mismatch, after the auth strategy has already handled 401.
