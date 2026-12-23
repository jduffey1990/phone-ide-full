async def with_connection(pool, work):
    conn = pool.acquire()
    result = await work(conn)
    pool.release(conn)
    return result
