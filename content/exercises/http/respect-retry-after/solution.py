from dataclasses import dataclass


@dataclass
class Response:
    status: int
    headers: dict
    body: object = None


def header(response, name):
    for key, value in response.headers.items():
        if key.lower() == name.lower():
            return value
    return None


def wait_before_retry(response, attempt, base=0.5, cap=30.0):
    hint = header(response, "Retry-After")
    if hint is not None and hint.strip().isdigit():
        wait = float(hint)
    else:
        wait = base * 2**attempt
    return min(wait, cap)


async def main():
    print(wait_before_retry(Response(429, {"Retry-After": "7"}), 0))
    print(wait_before_retry(Response(503, {"retry-after": "120"}), 0))
    print(wait_before_retry(Response(503, {}), 3))
