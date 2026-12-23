class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def team_ok(m):
    a, b = m.Team("a"), m.Team("b")
    a.members.append("x")
    return a.name == "a" and a.members == ["x"] and b.members == []


def test_Team():
    """Team"""
    assert team_ok(m)
