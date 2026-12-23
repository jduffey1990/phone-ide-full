from phone_ide import fetch_json


def build_url(base: str, params: dict) -> str:
    pass


async def main():
    url = build_url("https://jsonplaceholder.typicode.com/posts", {"userId": 1, "_limit": 3, "q": None})
    print(url)
    for post in await fetch_json(url):
        print(post["id"], post["title"][:40])
