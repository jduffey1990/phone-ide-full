from dataclasses import FrozenInstanceError


def test_set_dedupes():
    """The same seat twice is one set member"""
    assert len({Seat("A", 1), Seat("A", 1), Seat("A", 2)}) == 2


def test_dict_key():
    """A seat built separately finds the booking"""
    booked = {Seat("C", 7): "ann"}
    assert booked[Seat("C", 7)] == "ann"


def test_cannot_change():
    """Changing a seat raises"""
    seat = Seat("A", 1)
    try:
        seat.number = 2
        blocked = False
    except FrozenInstanceError:
        blocked = True
    assert blocked == True
