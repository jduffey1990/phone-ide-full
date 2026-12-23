def test_all_four_slices():
    assert slice_report([10, 20, 30, 40, 50]) == {
        "reversed": [50, 40, 30, 20, 10],
        "evens": [10, 30, 50],
        "odds": [20, 40],
        "last_three": [30, 40, 50],
    }


def test_short_list_no_error():
    out = slice_report([1, 2])
    assert out["last_three"] == [1, 2]
    assert out["reversed"] == [2, 1]


def test_does_not_mutate():
    data = [1, 2, 3]
    slice_report(data)
    assert data == [1, 2, 3]
