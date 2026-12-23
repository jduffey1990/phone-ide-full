`fetch` resolves for any response that arrives, so nothing throws until you do.
Order matters: test for 404 before the general `!res.ok`, since 404 is not ok.

Putting `null` in the return type (`Promise<User | null>`) makes the compiler force callers to handle the missing user.
