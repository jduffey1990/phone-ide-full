from phone_ide import fetch_json


def with_params(url: str, params: dict) -> str:
    ...


async def main():
    url = with_params("https://jsonplaceholder.typicode.com/posts?userId=1", {"_limit": 3})
    print(url)
    for post in await fetch_json(url):
        print(post["id"], post["title"][:40])
