from phone_ide import fetch_json


def user_card(user: dict) -> dict:
    company = user.get("company") or {}
    return {
        "name": user["name"],
        "email": user["email"],
        "company": company.get("name") or "none",
    }


async def main():
    print(user_card(await fetch_json("https://jsonplaceholder.typicode.com/users/1")))
