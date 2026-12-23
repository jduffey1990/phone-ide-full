from phone_ide import fetch_json


def user_card(user: dict) -> dict:
    ...


async def main():
    print(user_card(await fetch_json("https://jsonplaceholder.typicode.com/users/1")))
