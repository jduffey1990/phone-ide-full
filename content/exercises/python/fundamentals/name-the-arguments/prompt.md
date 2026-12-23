`transfer` moves `amount` cents from `source` to `target`.
`transfer(100, 'acct-1', 'acct-2')` and `transfer(100, 'acct-2', 'acct-1')` both run, and only one of them is what the caller meant.

Change the signature so `source` and `target` must be passed by name, while `amount` can stay positional.
`transfer(100, source='acct-1', target='acct-2')` must keep working.
