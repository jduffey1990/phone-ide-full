def test_basic():
    assert compare_rosters(["a", "b", "c"], ["b", "c", "d"]) == {
        "shared": ["b", "c"],
        "added": ["d"],
        "removed": ["a"],
    }


def test_dupes_collapse():
    out = compare_rosters(["a", "a", "b"], ["b", "b"])
    assert out == {"shared": ["b"], "added": [], "removed": ["a"]}


def test_empty():
    assert compare_rosters([], []) == {"shared": [], "added": [], "removed": []}
