from types import SimpleNamespace


def make_view():
    calls = []

    def view(request):
        calls.append(request.path)
        return Response(200, "ok")

    return view, calls


def req(path, key=None):
    headers = {} if key is None else {"X-Api-Key": key}
    return SimpleNamespace(path=path, headers=headers)


def test_missing_key_is_401():
    """No key under /api/ is a 401"""
    view, calls = make_view()
    assert ApiKeyMiddleware(view)(req("/api/orders/")).status == 401


def test_view_does_not_run():
    """A refused request never reaches the view"""
    view, calls = make_view()
    ApiKeyMiddleware(view)(req("/api/orders/", "stolen"))
    assert calls == []


def test_valid_key_passes():
    """A valid key reaches the view once"""
    view, calls = make_view()
    r = ApiKeyMiddleware(view)(req("/api/orders/", "key-live-2"))
    assert (r.status, calls) == (200, ["/api/orders/"])


def test_other_paths_untouched():
    """Pages outside /api/ need no key, /apiary/ included"""
    view, calls = make_view()
    mw = ApiKeyMiddleware(view)
    statuses = [mw(req("/about/")).status, mw(req("/apiary/")).status]
    assert statuses == [200, 200]
