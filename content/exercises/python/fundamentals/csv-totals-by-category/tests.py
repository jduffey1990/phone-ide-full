import io

SALES = 'date,category,item,amount\n2026-01-03,tours,Sunset Cruise,120.00\n2026-01-03,tours,City Walk,45.00\n2026-01-04,rentals,Kayak,30.00\n2026-01-04,rentals,Bike,20.00\n2026-01-05,tours,Wine Tasting,85.50\n2026-01-05,food,Box Lunch,15.50\n2026-01-06,rentals,Paddleboard,40.00\n'


def _totals():
    return totals_by_category(io.StringIO(SALES))


def test_totals_per_category():
    totals = _totals()
    expected = {"tours": 250.50, "rentals": 90.00, "food": 15.50}
    assert set(totals) == set(expected)
    for key, value in expected.items():
        assert abs(totals[key] - value) < 1e-9


def test_values_are_floats_not_strings():
    totals = _totals()
    assert all(isinstance(v, float) for v in totals.values())


def test_returns_plain_dict():
    totals = _totals()
    assert type(totals) is dict
