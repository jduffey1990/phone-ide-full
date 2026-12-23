class _Namespace:
    """Gives the checks below `m.name` access to the learner's functions."""

    def __getattr__(self, name):
        return globals()[name]


m = _Namespace()


def dog_ok(m):
    d = m.Dog("Rex", "lab")
    a = m.Animal("Cat")
    return d.name == "Rex" and d.breed == "lab" and d.speak() == "Woof" and a.speak() == "..." and isinstance(d, m.Animal)


def test_Animal___Dog():
    """Animal / Dog"""
    assert dog_ok(m)
