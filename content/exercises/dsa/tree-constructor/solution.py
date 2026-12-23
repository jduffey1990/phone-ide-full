from collections import Counter


def tree_constructor(pairs: list[str]) -> bool:
    edges = [tuple(p.strip("()").split(",")) for p in pairs]
    children = [c for c, _ in edges]
    parents = [p for _, p in edges]

    if len(set(children)) != len(children):
        return False
    if any(n > 2 for n in Counter(parents).values()):
        return False
    roots = set(parents) - set(children)
    return len(roots) == 1
