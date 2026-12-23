def test_equal_ignoring_case():
    """Case does not matter for equality"""
    assert Email("Ann@x.io") == Email("ann@X.IO")


def test_set_dedupes():
    """Two spellings of one address are one set member"""
    assert len({Email("Ann@x.io"), Email("ann@X.IO"), Email("bo@x.io")}) == 2


def test_dict_key():
    """Look up with a differently cased address"""
    owners = {Email("Ann@x.io"): "ann"}
    assert owners[Email("ANN@x.io")] == "ann"


def test_not_equal_to_str():
    """An Email is not equal to a plain string"""
    assert (Email("a@x.io") == "a@x.io") == False
