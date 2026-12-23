import json

BASE = "https://jsonplaceholder.typicode.com"


async def get_user(user_id: int, fetch) -> dict:
    res = await fetch(f"{BASE}/users/{user_id}")
    if res.ok:
        return await res.json()
    text = await res.text()
    message = f"HTTP {res.status}"
    try:
        body = json.loads(text)
    except ValueError:
        body = None
    if isinstance(body, dict) and body.get("message"):
        message = body["message"]
    raise RuntimeError(message)


async def main():
    from pyodide.http import pyfetch

    print((await get_user(1, pyfetch))["name"])
    try:
        await get_user(999, pyfetch)
    except Exception as e:
        print(e)
