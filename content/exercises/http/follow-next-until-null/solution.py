from urllib.parse import parse_qs, urlsplit

from phone_ide import fetch_json


async def all_names(url: str, fetch_json) -> list[str]:
    names = []
    while url is not None:
        page = await fetch_json(url)
        names.extend(item["name"] for item in page["results"])
        url = page["next"]
    return names


COMMENTS = "https://jsonplaceholder.typicode.com/comments"
TOTAL = 500


async def comment_pages(url: str) -> dict:
    query = parse_qs(urlsplit(url).query)
    start, limit = int(query["_start"][0]), int(query["_limit"][0])
    following = start + limit
    more = following < TOTAL
    return {
        "results": await fetch_json(url),
        "next": f"{COMMENTS}?_start={following}&_limit={limit}" if more else None,
    }


async def main():
    names = await all_names(f"{COMMENTS}?_start=485&_limit=5", comment_pages)
    print(len(names), "names, last:", names[-1])
