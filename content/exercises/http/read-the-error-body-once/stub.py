BASE = "https://jsonplaceholder.typicode.com"


async def get_user(user_id: int, fetch) -> dict:
    res = await fetch(f"{BASE}/users/{user_id}")
    if res.ok:
        return await res.json()
    try:
        message = (await res.json()).get("message")
    except ValueError:
        message = await res.text()
    raise RuntimeError(message or f"HTTP {res.status}")


async def main():
    from pyodide.http import pyfetch

    print((await get_user(1, pyfetch))["name"])
    try:
        await get_user(999, pyfetch)
    except Exception as e:
        print(e)
