`res.json()` returns `Promise<any>`, and `any` flows silently into whatever type you assign it to: the annotation `User` on raw data is a claim, not a check.
Types are erased before the code runs, so only `typeof` tests can make the claim true.

`typeof null` is `"object"`, so a check for an object has to rule out `null` separately.
