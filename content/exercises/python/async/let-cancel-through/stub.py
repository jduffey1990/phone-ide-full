import asyncio


async def poll(check, log):
    while True:
        try:
            await check()
        except asyncio.CancelledError:
            log.append("stopped")
            return
        except Exception as e:
            log.append(f"error: {e}")
