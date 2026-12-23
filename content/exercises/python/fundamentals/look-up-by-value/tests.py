def test_member():
    """The result is the member itself"""
    assert parse_status("open") is Status.OPEN


def test_case_and_spaces():
    """Case and surrounding spaces are ignored"""
    assert parse_status(" On_Hold ") is Status.ON_HOLD


def test_unknown():
    """Unknown text raises ValueError"""
    try:
        parse_status("archived")
        raised = None
    except Exception as e:
        raised = type(e)
    assert raised is ValueError
