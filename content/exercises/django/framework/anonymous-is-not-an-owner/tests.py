from types import SimpleNamespace


def req(method, user_id=None, is_staff=False):
    return SimpleNamespace(method=method, user_id=user_id, is_staff=is_staff)


def post(owner_id):
    return SimpleNamespace(owner_id=owner_id)


def test_anyone_reads():
    """An anonymous visitor can read"""
    assert has_object_permission(req("HEAD"), post(None)) == True


def test_anonymous_cannot_delete_orphan():
    """An anonymous visitor cannot delete a post whose owner was deleted"""
    assert has_object_permission(req("DELETE"), post(None)) == False


def test_anonymous_cannot_edit():
    """An anonymous visitor cannot edit someone's post"""
    assert has_object_permission(req("PATCH"), post(7)) == False


def test_owner_edits():
    """The owner can edit"""
    assert has_object_permission(req("PATCH", user_id=7), post(7)) == True


def test_other_user_cannot():
    """Another signed-in user cannot edit"""
    assert has_object_permission(req("PATCH", user_id=8), post(7)) == False


def test_staff_edits_orphan():
    """Staff can clean up an orphaned post"""
    assert has_object_permission(req("DELETE", user_id=1, is_staff=True), post(None)) == True
