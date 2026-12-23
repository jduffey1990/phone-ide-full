async def record_view(db, post_id):
    await db.add(post_id, "views", 1)
