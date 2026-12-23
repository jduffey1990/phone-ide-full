def test_next_first():
    """next listed first"""
    header = '<https://x.test/i?page=2>; rel="next", <https://x.test/i?page=9>; rel="last"'
    assert next_link(header) == "https://x.test/i?page=2"


def test_next_in_the_middle():
    """next listed after prev"""
    header = (
        '<https://x.test/i?page=1>; rel="prev", <https://x.test/i?page=3>; rel="next", '
        '<https://x.test/i?page=9>; rel="last"'
    )
    assert next_link(header) == "https://x.test/i?page=3"


def test_last_page():
    """The last page has no next"""
    header = '<https://x.test/i?page=1>; rel="first", <https://x.test/i?page=8>; rel="prev"'
    assert next_link(header) is None


def test_no_header():
    """A null header means no next"""
    assert next_link(None) is None


def test_empty_header():
    """An empty header means no next"""
    assert next_link("") is None


def test_comma_in_url():
    """A comma inside a URL does not split it"""
    header = '<https://x.test/i?labels=bug,ui&page=2>; rel="next", <https://x.test/i?labels=bug,ui&page=4>; rel="last"'
    assert next_link(header) == "https://x.test/i?labels=bug,ui&page=2"


def test_several_rel_values():
    """rel="next last" on the second-to-last page still counts as next"""
    header = '<https://x.test/i?page=1>; rel="prev", <https://x.test/i?page=3>; rel="next last"'
    assert next_link(header) == "https://x.test/i?page=3"
