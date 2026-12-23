async def record_view(db, post_id):
    views = await db.get(post_id, "views")
    await db.set(post_id, "views", views + 1)
