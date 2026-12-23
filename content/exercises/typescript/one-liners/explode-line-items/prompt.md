Each order holds a list of SKUs. Return one row per SKU, tagged with its order id.

```
[{ id: 1, skus: ["a", "b"] }, { id: 2, skus: [] }, { id: 3, skus: ["c"] }]
```

gives

```
[{ orderId: 1, sku: "a" }, { orderId: 1, sku: "b" }, { orderId: 3, sku: "c" }]
```

One line.
