def test_each_has_its_own():
    """Each sender remembers its own channel"""
    assert [s() for s in make_senders(["email", "sms"])] == ["sent via email", "sent via sms"]


def test_three():
    """Three channels, three different senders"""
    assert [s() for s in make_senders(["a", "b", "c"])] == ["sent via a", "sent via b", "sent via c"]


def test_no_channels():
    """No channels, no senders"""
    assert make_senders([]) == []
