def test_crosses_month():
    assert date_range("2022-02-27", "2022-03-02") == [
        "2022-02-27", "2022-02-28", "2022-03-01", "2022-03-02",
    ]


def test_single_day():
    assert date_range("2022-02-04", "2022-02-04") == ["2022-02-04"]


def test_reversed_is_empty():
    assert date_range("2022-02-05", "2022-02-04") == []


def test_feb_4_to_28_has_25_days():
    assert len(date_range("2022-02-04", "2022-02-28")) == 25
