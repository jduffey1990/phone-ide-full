CUSTOMERS = [
    {"name": "Ada", "city": "Denver", "active": True},
    {"name": "Grace", "city": "Boulder", "active": False},
    {"name": "Linus", "city": "Denver", "active": False},
    {"name": "Dana", "city": None, "active": False},
]


def names(rows):
    return [r["name"] for r in rows]


def test_all_conditions_together():
    """Only the row matching city AND active is removed"""
    assert names(exclude(CUSTOMERS, city="Denver", active=False)) == ["Ada", "Grace", "Dana"]


def test_single_condition():
    """One condition removes its matches"""
    assert names(exclude(CUSTOMERS, city="Denver")) == ["Grace", "Dana"]


def test_null_kept():
    """A NULL city is not Denver, so Dana stays"""
    assert "Dana" in names(exclude(CUSTOMERS, city="Denver"))


def test_chained_is_different():
    """Chaining two excludes removes either match"""
    assert names(exclude(exclude(CUSTOMERS, city="Denver"), active=False)) == []
