def test_split_lines():
    """split_lines"""
    assert split_lines("a\nb\n") == ["a", "b"]


def test_join_with_space():
    """join_with_space"""
    assert join_with_space(["a", "b"]) == "a b"


def test_join_numbers():
    """join_numbers"""
    assert join_numbers([1, 2, 3]) == "1,2,3"
