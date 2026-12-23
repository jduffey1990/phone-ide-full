TREE = {
    "name": "shop",
    "children": [
        {"name": "tea", "children": [{"name": "green"}, {"name": "black"}]},
        {"name": "mugs"},
    ],
}


def test_depth_first():
    """Parent first, each subtree finished before the next"""
    assert list(walk(TREE)) == ["shop", "tea", "green", "black", "mugs"]


def test_leaf():
    """A category with no children yields just itself"""
    assert list(walk({"name": "solo"})) == ["solo"]


def test_lazy():
    """Walking is lazy: the first name comes without visiting the rest"""
    gen = walk({"name": "root", "children": [{"name": "child"}]})
    assert next(gen) == "root"
