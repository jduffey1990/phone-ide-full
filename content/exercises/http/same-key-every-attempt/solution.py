import uuid

from phone_ide import fetch_json

ORDERS_URL = "https://jsonplaceholder.typicode.com/posts"


async def create_order(order, post, new_key, attempts=3):
    headers = {"Idempotency-Key": new_key()}
    for attempt in range(attempts):
        try:
            return await post(ORDERS_URL, order, headers)
        except TimeoutError:
            if attempt == attempts - 1:
                raise


async def main():
    async def post(url, body, headers):
        return await fetch_json(url, method="POST", headers=headers, body=body)

    print(await create_order({"title": "1 x tea"}, post, lambda: str(uuid.uuid4())))
