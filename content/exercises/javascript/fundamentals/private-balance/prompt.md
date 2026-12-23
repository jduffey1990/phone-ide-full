Finish `Account`:

- `deposit(n)` adds `n`.
- `withdraw(n)` takes `n` out, and throws when there is not enough.
- `balance` reads the current amount.

The amount must be impossible to see or change from outside: `Object.keys(account)` is `[]`, `JSON.stringify(account)` is `"{}"`, and assigning to `account.balance` fails.
