from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def all_comments(fetch_json, per_page=10):
    ...


async def main():
    comments = await all_comments(fetch_json, per_page=100)
    print(len(comments), "comments")
