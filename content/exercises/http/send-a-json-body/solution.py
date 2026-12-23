import json

BASE = "https://jsonplaceholder.typicode.com"


async def create_todo(todo: dict, fetch) -> dict:
    res = await fetch(
        f"{BASE}/todos",
        method="POST",
        headers={"Content-Type": "application/json"},
        body=json.dumps(todo),
    )
    if not res.ok:
        raise RuntimeError(f"HTTP {res.status}")
    return await res.json()


async def main():
    from pyodide.http import pyfetch

    todo = {"title": "practice on the phone", "completed": False}
    print(await create_todo(todo, pyfetch))
