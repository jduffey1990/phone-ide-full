def make_receiver(name, log):
    """A fresh function each call, like a module body running twice."""

    def receiver(sender, **kwargs):
        log.append(name)
        return name

    return receiver


def test_same_uid_twice():
    """Two fresh receivers with the same dispatch_uid run once"""
    log = []
    s = Signal()
    s.connect(make_receiver("welcome", log), dispatch_uid="send_welcome")
    s.connect(make_receiver("welcome", log), dispatch_uid="send_welcome")
    s.send(sender="User")
    assert log == ["welcome"]


def test_same_function_twice():
    """The same function connected twice runs once"""
    log = []
    s = Signal()
    r = make_receiver("audit", log)
    s.connect(r)
    s.connect(r)
    s.send(sender="User")
    assert log == ["audit"]


def test_different_receivers_in_order():
    """Different receivers all run, in connection order"""
    log = []
    s = Signal()
    s.connect(make_receiver("welcome", log), dispatch_uid="send_welcome")
    s.connect(make_receiver("audit", log))
    s.connect(make_receiver("crm", log), dispatch_uid="sync_crm")
    s.send(sender="User")
    assert log == ["welcome", "audit", "crm"]


def test_send_returns_results():
    """send returns each receiver's result"""
    log = []
    s = Signal()
    s.connect(make_receiver("welcome", log), dispatch_uid="send_welcome")
    assert [result for _, result in s.send(sender="User")] == ["welcome"]
