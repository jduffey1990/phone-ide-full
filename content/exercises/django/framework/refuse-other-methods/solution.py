class Response:
    def __init__(self, status, data=None, headers=None):
        self.status = status
        self.data = data
        self.headers = headers or {}


def article_view(request, articles):
    if request.method == "GET":
        return Response(200, list(articles))
    if request.method == "POST":
        articles.append(request.data)
        return Response(201, request.data)
    return Response(405, headers={"Allow": "GET, POST"})
