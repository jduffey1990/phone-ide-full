class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def user_ok(m):
    U = m.User
    return U("a", 1) == U("a", 1) and U("a", 1).age == 1 and repr(U("a", 1)) == "User(name='a', age=1)"


def test_User():
    """User"""
    assert user_ok(m)


def test_to_dict():
    """to_dict"""
    assert to_dict(User("a", 1)) == {"name": "a", "age": 1}
