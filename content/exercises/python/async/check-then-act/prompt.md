`Wallet.spend` checks the balance, asks an approval service, then takes the money.
It takes `amount` only if the balance covers it and `await approve(amount)` is `True`, and returns whether it was taken.

Two purchases of 80 at the same moment on a balance of 100 both go through and leave `-60`.
Fix it so concurrent spends can never take more than the balance.
The approval call must still happen before the money is taken.
