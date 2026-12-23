def test_apply_overrides():
    """In place: copy every pair from overrides into config, replacing on clashes."""
    args = [{"debug": False, "port": 80}, {"debug": True, "host": "x"}]
    apply_overrides(*args)
    assert args[0] == {"debug": True, "port": 80, "host": "x"}
