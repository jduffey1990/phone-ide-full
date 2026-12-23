def test_last_then_first():
    """Last name first, first name breaks ties"""
    people = [
        {"first": "Bo", "last": "Ng"},
        {"first": "Al", "last": "Ng"},
        {"first": "Cy", "last": "Ash"},
    ]
    assert [p["first"] for p in by_name(people)] == ["Cy", "Al", "Bo"]


def test_empty():
    """No people"""
    assert by_name([]) == []
