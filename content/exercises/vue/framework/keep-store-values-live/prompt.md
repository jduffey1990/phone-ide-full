`useCartStore` is a Pinia store with state `items`, getters `count` and `total`, and an action `addItem`.

Clicking the button adds items to the store, but the text never changes.
The line to fix is the one that destructures `count`, `total` and `addItem` from `cart`.
Keep the destructured names in the template.
