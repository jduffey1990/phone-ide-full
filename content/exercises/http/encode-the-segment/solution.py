from urllib.parse import quote

from phone_ide import fetch_json


def user_url(user_id: str) -> str:
    return f"https://jsonplaceholder.typicode.com/users/{quote(user_id, safe='')}"


async def main():
    user = await fetch_json(user_url("1"))
    print(user["name"], user["email"])
