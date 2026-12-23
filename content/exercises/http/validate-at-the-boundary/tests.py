def good():
    return {
        "id": 1,
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
        "address": {"street": "Kulas Light", "city": "Gwenborough"},
    }


def error_for(raw):
    try:
        result = parse_user(raw)
    except ValueError as e:
        return str(e)
    except Exception as e:
        return f"wrong exception type: {type(e).__name__}"
    return f"no error, returned {result!r}"


def test_parses():
    """A good user becomes the app's user, extra fields dropped"""
    assert parse_user(good()) == User(1, "Leanne Graham", "Sincere@april.biz", "Gwenborough")


def test_missing_email():
    """A missing field is an error that names it"""
    raw = good()
    del raw["email"]
    assert "email" in error_for(raw)


def test_missing_city():
    """A missing nested field names its path"""
    raw = good()
    raw["address"] = {"street": "Kulas Light"}
    assert "address.city" in error_for(raw)


def test_address_null():
    """A null address is an error naming address, not a crash"""
    raw = good()
    raw["address"] = None
    assert "address" in error_for(raw)


def test_name_null():
    """A null name is rejected"""
    raw = good()
    raw["name"] = None
    assert "name" in error_for(raw)


def test_id_as_text():
    """An id sent as text is rejected"""
    raw = good()
    raw["id"] = "1"
    assert "id" in error_for(raw)


def test_id_as_bool():
    """A boolean is not an id"""
    raw = good()
    raw["id"] = True
    assert "id" in error_for(raw)
