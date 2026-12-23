def test_one_change():
    """Only the changed field is sent"""
    assert patch_body({"title": "a", "body": "b"}, {"title": "new", "body": "b"}) == {"title": "new"}


def test_no_change():
    """Nothing changed, nothing to send"""
    assert patch_body({"title": "a"}, {"title": "a"}) == {}


def test_falsy_changes():
    """Changing to 0, empty string, or false is still a change"""
    before = {"views": 5, "note": "hi", "done": True}
    after = {"views": 0, "note": "", "done": False}
    assert patch_body(before, after) == {"views": 0, "note": "", "done": False}


def test_cleared_to_null():
    """Clearing a field to null is sent as null"""
    assert patch_body({"due": "2025-01-01"}, {"due": None}) == {"due": None}


def test_new_field():
    """A field that only exists in after is sent"""
    assert patch_body({"title": "a"}, {"title": "a", "due": "2025-01-01"}) == {"due": "2025-01-01"}


def test_new_field_set_to_null():
    """A new field is sent even when its value is null"""
    assert patch_body({"title": "a"}, {"title": "a", "due": None}) == {"due": None}
