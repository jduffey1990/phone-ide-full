class Transient(Exception):
    pass


async def with_retries(call, sleep, attempts=4, base=0.1, cap=1.0):
    for attempt in range(attempts):
        try:
            return await call()
        except Transient:
            if attempt == attempts - 1:
                raise
            await sleep(min(cap, base * 2**attempt))
