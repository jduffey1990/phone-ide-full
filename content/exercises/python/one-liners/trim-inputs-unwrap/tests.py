def test_trim_inputs():
    """Remove the whitespace from both ends of each field."""
    assert trim_inputs(["  bob ", "\tann\n", "x y"]) == ["bob", "ann", "x y"]


def test_unwrap():
    """Remove any '*' and '_' characters from both ends of each token: '**bold__' -> 'bold'."""
    assert unwrap(["**bold__", "_a_b_", "plain"]) == ["bold", "a_b", "plain"]
