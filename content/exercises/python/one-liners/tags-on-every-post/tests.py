def test_shared():
    """Tags on all posts"""
    assert common_tags([["py", "web"], ["web", "py", "db"], ["py", "web"]]) == ["py", "web"]


def test_one_post_lacks_it():
    """A tag missing from one post is out"""
    assert common_tags([["a", "b"], ["a", "b"], ["b"]]) == ["b"]


def test_single_post():
    """With one post, all its tags, once each"""
    assert common_tags([["z", "a", "z"]]) == ["a", "z"]


def test_nothing_shared():
    """Nothing in common"""
    assert common_tags([["a"], ["b"]]) == []
