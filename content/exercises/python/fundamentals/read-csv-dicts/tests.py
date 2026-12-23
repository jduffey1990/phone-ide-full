import io

SALES = 'date,category,item,amount\n2026-01-03,tours,Sunset Cruise,120.00\n2026-01-03,tours,City Walk,45.00\n2026-01-04,rentals,Kayak,30.00\n2026-01-04,rentals,Bike,20.00\n2026-01-05,tours,Wine Tasting,85.50\n2026-01-05,food,Box Lunch,15.50\n2026-01-06,rentals,Paddleboard,40.00\n'


def _rows():
    return read_rows(io.StringIO(SALES))


def test_returns_one_dict_per_data_row():
    rows = _rows()
    assert isinstance(rows, list)
    assert len(rows) == 7  # 7 data rows (header excluded)


def test_keys_come_from_header():
    rows = _rows()
    assert set(rows[0]) == {"date", "category", "item", "amount"}


def test_first_row_values():
    rows = _rows()
    assert rows[0] == {
        "date": "2026-01-03",
        "category": "tours",
        "item": "Sunset Cruise",
        "amount": "120.00",
    }


def test_values_stay_strings():
    rows = _rows()
    # No type conversion in this drill: amount is still text.
    assert rows[0]["amount"] == "120.00"
    assert isinstance(rows[0]["amount"], str)
