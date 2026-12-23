from dataclasses import dataclass


@dataclass
class Response:
    status: int
    headers: dict
    body: object = None


def wait_before_retry(response, attempt, base=0.5, cap=30.0):
    ...


async def main():
    print(wait_before_retry(Response(429, {"Retry-After": "7"}), 0))
    print(wait_before_retry(Response(503, {"retry-after": "120"}), 0))
    print(wait_before_retry(Response(503, {}), 3))
