A `Map` iterates its children in insertion order, not alphabetical order.
Either visit the keys sorted at each level and emit a node before its children, which produces the words already in order, or collect in any order and sort the result once.
