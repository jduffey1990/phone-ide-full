def test_case_merges():
    """Domains are compared lowercased"""
    assert domains(["ann@Example.com", "bo@example.com"]) == {"example.com"}


def test_at_in_local_part():
    """Only the last @ starts the domain"""
    assert domains(['"a@b"@mail.io']) == {"mail.io"}


def test_several():
    """Different domains stay separate"""
    assert domains(["x@a.org", "y@b.org", "z@a.org"]) == {"a.org", "b.org"}


def test_empty():
    """No emails, no domains"""
    assert domains([]) == set()
