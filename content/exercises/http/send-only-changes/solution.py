from phone_ide import fetch_json

BASE = "https://jsonplaceholder.typicode.com"

_MISSING = object()


def patch_body(before: dict, after: dict) -> dict:
    return {key: value for key, value in after.items() if before.get(key, _MISSING) != value}


async def main():
    post = await fetch_json(f"{BASE}/posts/1")
    edited = {**post, "title": "a better title"}
    body = patch_body(post, edited)
    print("sending", body)
    print(await fetch_json(f"{BASE}/posts/1", method="PATCH", body=body))
