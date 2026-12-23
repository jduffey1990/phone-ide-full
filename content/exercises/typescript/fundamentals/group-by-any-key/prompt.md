`groupBy` groups the items by `key(item)`, each group in input order.

It works on most inputs and crashes on a word list that contains `"constructor"`.

Make it work for any key, including `"constructor"`, `"toString"` and `"__proto__"`.
