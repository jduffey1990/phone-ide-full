SAFE_METHODS = ("GET", "HEAD", "OPTIONS")


def has_object_permission(request, post):
    if request.method in SAFE_METHODS:
        return True
    if request.user_id is None:
        return False
    return request.is_staff or request.user_id == post.owner_id
