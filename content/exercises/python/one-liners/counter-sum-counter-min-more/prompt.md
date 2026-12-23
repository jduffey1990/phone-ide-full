`counter_sum(a, b)`: Counter("ab") + Counter("a") -> {"a": 2, "b": 1}

`counter_min(a, b)`: multiset intersection: Counter("aab") & Counter("aaab") -> {"a": 2}

`expand_counter(c)`: Counter({"a": 2, "b": 1}) -> ["a", "a", "b"] (sorted)
