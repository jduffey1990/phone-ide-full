class FakeDb:
    def __init__(self):
        self.log = []

    def begin(self):
        self.log.append("begin")

    def commit(self):
        self.log.append("commit")

    def rollback(self):
        self.log.append("rollback")


def test_commit():
    """A clean block commits"""
    db = FakeDb()
    with Transaction(db):
        pass
    assert db.log == ["begin", "commit"]


def test_error_reaches_caller():
    """An error in the block rolls back and still reaches the caller"""
    db = FakeDb()
    try:
        with Transaction(db):
            raise KeyError("missing row")
        escaped = False
    except KeyError:
        escaped = True
    assert (escaped, db.log) == (True, ["begin", "rollback"])


def test_as_target():
    """The with statement binds the transaction"""
    db = FakeDb()
    with Transaction(db) as tx:
        assert tx.db is db
