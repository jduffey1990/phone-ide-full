from contextlib import asynccontextmanager


@asynccontextmanager
async def transaction(db):
    await db.begin()
    try:
        yield db
    except BaseException:
        await db.rollback()
        raise
    await db.commit()
