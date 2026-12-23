import asyncio


async def in_finish_order(ids, fetch):

    async def keyed(item_id):
        return item_id, await fetch(item_id)

    return [await done for done in asyncio.as_completed([keyed(i) for i in ids])]
