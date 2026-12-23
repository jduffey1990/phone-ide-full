from contextlib import asynccontextmanager


@asynccontextmanager
async def transaction(db):
    await db.begin()
    yield db
    await db.commit()
