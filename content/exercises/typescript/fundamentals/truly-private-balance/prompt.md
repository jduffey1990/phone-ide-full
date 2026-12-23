Code outside `Account` must not be able to see or change the balance at runtime: not by reading `account.balance`, not through `Object.keys` or `JSON.stringify`, and not by assigning to it.

`deposit` and `total` keep working.
