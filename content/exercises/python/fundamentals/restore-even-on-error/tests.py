def test_inside():
    """The value is set inside the block"""
    s = {"debug": False}
    with overridden(s, "debug", True):
        seen = s["debug"]
    assert seen == True


def test_restored():
    """The old value is back after a clean block"""
    s = {"debug": False}
    with overridden(s, "debug", True):
        pass
    assert s == {"debug": False}


def test_restored_after_error():
    """The old value is back after the block raises, and the error gets through"""
    s = {"debug": False}
    try:
        with overridden(s, "debug", True):
            raise RuntimeError("boom")
        escaped = False
    except RuntimeError:
        escaped = True
    assert (escaped, s) == (True, {"debug": False})
