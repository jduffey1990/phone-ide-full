import asyncio
from urllib.parse import parse_qs, urlsplit

from phone_ide import fetch_json

BASE = "https://api.test/entries"


async def all_names(fetch_json, page_size=100):
    ...


COMMENTS = "https://jsonplaceholder.typicode.com/comments"
TOTAL = 500


async def comment_pages(url: str) -> dict:
    query = parse_qs(urlsplit(url).query)
    limit, offset = query["limit"][0], query["offset"][0]
    items = await fetch_json(f"{COMMENTS}?_start={offset}&_limit={limit}")
    return {"count": TOTAL, "results": items}


async def main():
    names = await all_names(comment_pages, page_size=100)
    print(len(names), "names, first:", names[0], "/ last:", names[-1])
