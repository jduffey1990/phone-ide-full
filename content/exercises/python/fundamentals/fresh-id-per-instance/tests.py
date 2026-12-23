def test_ids_differ():
    """Two tickets get different ids"""
    a, b = Ticket("printer"), Ticket("vpn")
    assert a.id != b.id


def test_ids_increase():
    """Each ticket gets the next id"""
    a, b, c = Ticket("a"), Ticket("b"), Ticket("c")
    assert (b.id - a.id, c.id - b.id) == (1, 1)


def test_explicit_id():
    """An explicit id is kept"""
    assert Ticket("x", id=99).id == 99
