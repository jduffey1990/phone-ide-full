def test_present():
    """The city when everything is there"""
    assert city_of({"address": {"city": "Lakewood"}}) == "Lakewood"


def test_no_address_key():
    """No address key"""
    assert city_of({"name": "ann"}) is None


def test_null_address():
    """An address that is null in the JSON"""
    assert city_of({"address": None}) is None


def test_no_city():
    """An address without a city"""
    assert city_of({"address": {}}) is None
