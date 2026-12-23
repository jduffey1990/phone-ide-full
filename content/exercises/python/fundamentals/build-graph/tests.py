def test_build_graph():
    """build_graph"""
    assert build_graph([(1, 2), (2, 3)]) == {1: [2], 2: [1, 3], 3: [2]}
