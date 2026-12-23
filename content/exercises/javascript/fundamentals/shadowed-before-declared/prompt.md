`finalPrice` applies the store discount, then stacks a member discount on top for members.

- `finalPrice(100, false)` is `90`
- `finalPrice(100, true)` is `85.5`

Right now it throws for every input.
Fix it so both discounts still exist and the outer constant stays where it is.
