PEOPLE = [{"name": "Sarah", "age": 30}, {"name": "Bobby", "age": 40}, {"name": "Alice", "age": 40}]


def test_youngest():
    """youngest"""
    assert youngest(PEOPLE)["name"] == "Sarah"
