def test_file_extension():
    """file_extension"""
    assert file_extension("a/b.txt") == ".txt"


def test_file_stem():
    """file_stem"""
    assert file_stem("a/b.txt") == "b"


def test_file_name():
    """file_name"""
    assert file_name("a/b.txt") == "b.txt"
