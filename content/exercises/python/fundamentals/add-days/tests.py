def test_month_rollover():
    assert add_days("2022-02-27", 3) == "2022-03-02"


def test_year_rollover_backwards():
    assert add_days("2022-01-01", -1) == "2021-12-31"


def test_zero():
    assert add_days("2022-02-04", 0) == "2022-02-04"


def test_big_jump():
    assert add_days("2020-02-29", 366) == "2021-03-01"
