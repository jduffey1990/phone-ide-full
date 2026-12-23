async def with_connection(pool, work):
    conn = pool.acquire()
    try:
        return await work(conn)
    finally:
        pool.release(conn)
