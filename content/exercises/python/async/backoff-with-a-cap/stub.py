class Transient(Exception):
    pass


async def with_retries(call, sleep, attempts=4, base=0.1, cap=1.0):
    ...
