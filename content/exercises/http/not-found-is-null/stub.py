from phone_ide import FetchError, fetch_json

BASE = "https://jsonplaceholder.typicode.com"


async def find_user(user_id: int, fetch_json) -> dict | None:
    ...


async def main():
    print(await find_user(1, fetch_json))
    print(await find_user(999, fetch_json))
