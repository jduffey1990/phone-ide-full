import copy

_SAMPLE = [
    {"date": "2022-02-04", "timestamp": "2022-02-04T06:00:00:000Z", "value": 10},
    {"date": "2022-02-06", "timestamp": "2022-02-06T06:00:00:000Z", "value": 7},
    {"date": "2022-02-28", "timestamp": "2022-02-28T06:00:00:000Z", "value": 3},
]


def _fill(data, start="2022-02-04", end="2022-02-28"):
    result = fill_missing_dates(copy.deepcopy(data), start, end)
    assert isinstance(result, list), "expected a list of records"
    return result


def _dates(records):
    return [record["date"] for record in records]


def test_every_day_once():
    """Every day in the range appears exactly once"""
    expected = [f"2022-02-{day:02d}" for day in range(4, 29)]
    assert sorted(_dates(_fill(_SAMPLE))) == expected


def test_filler_record():
    """A missing day gets value 0 and the 05:00 timestamp"""
    by_date = {record["date"]: record for record in _fill(_SAMPLE)}
    assert by_date.get("2022-02-05") == {
        "date": "2022-02-05",
        "timestamp": "2022-02-05T05:00:00:000Z",
        "value": 0,
    }


def test_existing_records_kept():
    """A day that already has a record keeps it unchanged"""
    by_date = {record["date"]: record for record in _fill(_SAMPLE)}
    assert by_date.get("2022-02-06") == {
        "date": "2022-02-06",
        "timestamp": "2022-02-06T06:00:00:000Z",
        "value": 7,
    }


def test_sorted_by_date():
    """Records that arrive out of order come back earliest first"""
    shuffled = [_SAMPLE[2], _SAMPLE[0], _SAMPLE[1]]
    result = _fill(shuffled, "2022-02-04", "2022-02-28")
    assert _dates(result) == [f"2022-02-{day:02d}" for day in range(4, 29)]


def test_input_not_changed():
    """The list passed in is left as it was"""
    data = copy.deepcopy(_SAMPLE)
    fill_missing_dates(data, "2022-02-04", "2022-02-28")
    assert data == _SAMPLE


def test_nothing_missing():
    """A range with no gaps comes back with nothing added"""
    full = [
        {"date": "2022-02-04", "timestamp": "2022-02-04T06:00:00:000Z", "value": 1},
        {"date": "2022-02-05", "timestamp": "2022-02-05T06:00:00:000Z", "value": 2},
        {"date": "2022-02-06", "timestamp": "2022-02-06T06:00:00:000Z", "value": 3},
    ]
    assert _fill(full, "2022-02-04", "2022-02-06") == full


def test_no_records():
    """With no records at all, every day in the range is filled"""
    assert _fill([], "2022-02-04", "2022-02-06") == [
        {"date": "2022-02-04", "timestamp": "2022-02-04T05:00:00:000Z", "value": 0},
        {"date": "2022-02-05", "timestamp": "2022-02-05T05:00:00:000Z", "value": 0},
        {"date": "2022-02-06", "timestamp": "2022-02-06T05:00:00:000Z", "value": 0},
    ]


def test_single_day():
    """A range of one day includes that day"""
    assert _dates(_fill([], "2022-02-10", "2022-02-10")) == ["2022-02-10"]


def test_month_boundary():
    """The walk rolls from 28 February into March"""
    assert _dates(_fill([], "2022-02-27", "2022-03-02")) == [
        "2022-02-27",
        "2022-02-28",
        "2022-03-01",
        "2022-03-02",
    ]


def test_leap_day():
    """A leap year has a 29 February"""
    assert _dates(_fill([], "2024-02-28", "2024-03-01")) == [
        "2024-02-28",
        "2024-02-29",
        "2024-03-01",
    ]


def test_year_boundary():
    """The walk rolls from 31 December into the next year"""
    assert _dates(_fill([], "2022-12-31", "2023-01-01")) == ["2022-12-31", "2023-01-01"]


def test_a_full_year():
    """A whole year of days with one record in the middle"""
    data = [{"date": "2023-07-01", "timestamp": "2023-07-01T06:00:00:000Z", "value": 5}]
    result = _fill(data, "2023-01-01", "2023-12-31")
    assert (len(result), result[181]) == (365, data[0])
