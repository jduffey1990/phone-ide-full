Comparing `None < "2025-01-15"` raises `TypeError`, so a plain `key=lambda t: t["due"]` crashes on the first undated task.

The key `(t["due"] is None, t["due"])` starts with a bool, and `False < True`.
Tuple comparison first checks the elements for equality from the left and only orders by the first unequal pair.
A dated and an undated task differ at the bool, so their second elements are never compared.
Two undated tasks have equal keys, `(True, None) == (True, None)`, and the stable sort keeps their input order.

Rule of thumb: `(x is None, x)` sorts missing values last without a sentinel date.
