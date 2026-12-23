def test_sorts():
    """Priority first, then name"""
    jobs = [Job(2, "b", {}), Job(1, "z", {"x": 1}), Job(1, "a", {})]
    assert [j.name for j in sorted(jobs)] == ["a", "z", "b"]


def test_payload_ignored_in_ordering():
    """Same priority and name never reaches the payloads"""
    assert sorted([Job(1, "a", {"k": 2}), Job(1, "a", {"k": 1})])[0].payload == {"k": 2}


def test_payload_ignored_in_equality():
    """Same priority and name are equal jobs"""
    assert Job(1, "a", {"x": 1}) == Job(1, "a", {"y": 2})
