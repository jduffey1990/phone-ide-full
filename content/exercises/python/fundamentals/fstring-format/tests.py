def test_alignment_and_decimals():
    out = format_receipt([("kayak", 12.5), ("hike", 8.0)])
    assert out == ["kayak     12.50", "hike       8.00"]


def test_each_line_width_is_15():
    # 8-wide name + 7-wide price = 15 chars
    out = format_receipt([("kayak", 12.5)])
    assert len(out[0]) == 15


def test_empty():
    assert format_receipt([]) == []
