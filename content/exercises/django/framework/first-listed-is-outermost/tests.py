def make_mw(name, log):
    def factory(get_response):
        def handler(request):
            log.append(f"{name} in")
            response = get_response(request)
            log.append(f"{name} out")
            return response

        return handler

    return factory


def make_view(log):
    def view(request):
        log.append("view")
        return "response"

    return view


def test_order():
    """A, B, C: requests go in A-B-C, responses come out C-B-A"""
    log = []
    handler = build_handler([make_mw("A", log), make_mw("B", log), make_mw("C", log)], make_view(log))
    handler("req")
    assert log == ["A in", "B in", "C in", "view", "C out", "B out", "A out"]


def test_response_passes_through():
    """The view's response comes back out"""
    log = []
    assert build_handler([make_mw("A", log)], make_view(log))("req") == "response"


def test_no_middleware():
    """With no middleware the handler is the view"""
    log = []
    build_handler([], make_view(log))("req")
    assert log == ["view"]
