def test_less_or_equal():
    """Equal sizes are <= each other"""
    assert (Size("M") <= Size("M")) == True


def test_greater_or_equal():
    """XL >= L"""
    assert (Size("XL") >= Size("L")) == True


def test_not_alphabetical():
    """S is smaller than M even though M comes first alphabetically"""
    assert (Size("S") < Size("M"), Size("S") >= Size("M")) == (True, False)


def test_sorting():
    """Sizes sort in size order"""
    sizes = [Size(x) for x in ["L", "XS", "XL", "M", "S"]]
    assert [s.label for s in sorted(sizes)] == ["XS", "S", "M", "L", "XL"]
