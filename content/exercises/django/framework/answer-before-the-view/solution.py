class Response:
    def __init__(self, status, data=None):
        self.status = status
        self.data = data


class ApiKeyMiddleware:

    VALID_KEYS = {"key-live-1", "key-live-2"}

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith("/api/"):
            if request.headers.get("X-Api-Key") not in self.VALID_KEYS:
                return Response(401, {"detail": "missing or invalid API key"})
        return self.get_response(request)
