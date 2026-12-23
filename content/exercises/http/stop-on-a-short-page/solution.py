from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def all_comments(fetch_json, per_page=10):
    comments = []
    page = 1
    while True:
        batch = await fetch_json(f"{BASE}/comments?_page={page}&_limit={per_page}")
        comments.extend(batch)
        if len(batch) < per_page:
            return comments
        page += 1


async def main():
    comments = await all_comments(fetch_json, per_page=100)
    print(len(comments), "comments")
