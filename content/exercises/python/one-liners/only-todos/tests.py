def test_only_todos():
    """Keep the lines that begin with 'TODO'."""
    assert only_todos(["TODO fix", "done TODO", "TODO", "todo x"]) == ["TODO fix", "TODO"]
