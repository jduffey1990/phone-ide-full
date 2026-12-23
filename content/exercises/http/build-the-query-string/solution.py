from urllib.parse import urlencode

from phone_ide import fetch_json


def build_url(base: str, params: dict) -> str:
    clean = {k: v for k, v in params.items() if v is not None}
    if not clean:
        return base
    return f"{base}?{urlencode(clean)}"


async def main():
    url = build_url("https://jsonplaceholder.typicode.com/posts", {"userId": 1, "_limit": 3, "q": None})
    print(url)
    for post in await fetch_json(url):
        print(post["id"], post["title"][:40])
