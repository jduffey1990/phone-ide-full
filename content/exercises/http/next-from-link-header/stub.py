from phone_ide import fetch_json

SAMPLE = (
    '<https://jsonplaceholder.typicode.com/posts?_page=2&_limit=3>; rel="next", '
    '<https://jsonplaceholder.typicode.com/posts?_page=34&_limit=3>; rel="last"'
)


def next_link(header: str | None) -> str | None:
    ...


async def main():
    url = next_link(SAMPLE)
    print("next page:", url)
    for post in await fetch_json(url):
        print(post["id"], post["title"][:40])
