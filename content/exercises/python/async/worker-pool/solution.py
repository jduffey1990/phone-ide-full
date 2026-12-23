import asyncio


async def run_pool(jobs, handle, workers):
    queue = asyncio.Queue()
    for index, job in enumerate(jobs):
        queue.put_nowait((index, job))
    results = [None] * len(jobs)

    async def worker():
        while not queue.empty():
            index, job = queue.get_nowait()
            results[index] = await handle(job)

    await asyncio.gather(*(worker() for _ in range(workers)))
    return results
