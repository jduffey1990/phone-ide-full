def test_simple():
    """Each room maps to its guest"""
    assert occupants([("ann", 101), ("bob", 102)], set()) == {101: "ann", 102: "bob"}


def test_later_booking_wins():
    """A later booking of a room replaces the earlier one"""
    assert occupants([("ann", 101), ("cy", 101)], set()) == {101: "cy"}


def test_cancelled_does_not_overwrite():
    """A cancelled later booking leaves the earlier guest in the room"""
    assert occupants([("ann", 101), ("bob", 101)], {"bob"}) == {101: "ann"}


def test_all_cancelled():
    """A room whose only booking was cancelled is not listed"""
    assert occupants([("bob", 7)], {"bob"}) == {}
