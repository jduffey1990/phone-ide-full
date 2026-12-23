def test_join_sorted_chars():
    """join_sorted_chars"""
    assert join_sorted_chars("cab") == "abc"


def test_title_case():
    """title_case"""
    assert title_case("hello big world") == "Hello Big World"


def test_capitalize_first():
    """capitalize_first"""
    assert capitalize_first("hELLO wORLD") == "Hello world"
