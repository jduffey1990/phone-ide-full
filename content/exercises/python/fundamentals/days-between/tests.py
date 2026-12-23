def test_same_month():
    assert days_between("2022-02-04", "2022-02-28") == 24


def test_month_rollover_non_leap():
    assert days_between("2022-02-28", "2022-03-01") == 1


def test_leap_year():
    assert days_between("2024-02-28", "2024-03-01") == 2


def test_negative():
    assert days_between("2022-03-01", "2022-02-01") == -28


def test_zero():
    assert days_between("2022-01-01", "2022-01-01") == 0
