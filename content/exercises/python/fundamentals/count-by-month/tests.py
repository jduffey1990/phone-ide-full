TS = [
    "2016-12-31T23:59:59Z",
    "2017-01-06T09:00:00Z",
    "2017-01-20T18:30:00Z",
    "2017-03-02T00:00:00Z",
    "2017-03-15T12:00:00Z",
    "2017-03-29T05:05:05Z",
    "2017-11-11T11:11:11Z",
    "2017-12-31T23:59:59Z",
    "2018-01-01T00:00:00Z",
]


def test_counts():
    assert count_by_month(TS, 2017) == {
        "2017-01": 2, "2017-03": 3, "2017-11": 1, "2017-12": 1,
    }


def test_keys_ascending():
    out = count_by_month(list(reversed(TS)), 2017)
    assert list(out) == sorted(out)


def test_other_year():
    assert count_by_month(TS, 2018) == {"2018-01": 1}


def test_no_matches():
    assert count_by_month(TS, 2020) == {}
