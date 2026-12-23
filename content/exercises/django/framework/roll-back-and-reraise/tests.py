def transfer(store, src, dst, amount):
    store[src] -= amount
    if store[src] < 0:
        raise ValueError("insufficient funds")
    store[dst] += amount


def test_success_commits():
    """A block that finishes keeps its changes"""
    store = {"ada": 100, "bob": 0}
    with atomic(store):
        transfer(store, "ada", "bob", 70)
    assert store == {"ada": 30, "bob": 70}


def test_failure_rolls_back():
    """A block that raises leaves the store as it was"""
    store = {"ada": 50, "bob": 0}
    try:
        with atomic(store):
            transfer(store, "ada", "bob", 70)
    except ValueError:
        pass
    assert store == {"ada": 50, "bob": 0}


def test_exception_escapes():
    """The caller still sees the exception"""
    store = {"ada": 50, "bob": 0}
    raised = False
    try:
        with atomic(store):
            transfer(store, "ada", "bob", 70)
    except ValueError:
        raised = True
    assert raised == True


def test_new_keys_removed():
    """A key added inside a failed block is gone afterwards"""
    store = {"ada": 50}
    try:
        with atomic(store):
            store["mallory"] = 1_000_000
            raise KeyError("boom")
    except KeyError:
        pass
    assert store == {"ada": 50}


def test_nested_block():
    """A failed inner block undoes only its own changes"""
    store = {"ada": 100, "bob": 0, "fee": 0}
    with atomic(store):
        transfer(store, "ada", "bob", 70)
        try:
            with atomic(store):
                transfer(store, "ada", "fee", 50)
        except ValueError:
            pass
    assert store == {"ada": 30, "bob": 70, "fee": 0}
