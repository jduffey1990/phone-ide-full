import asyncio


async def load_page(user_id, fetch_user, fetch_posts, fetch_ads):
    ads_task = asyncio.create_task(fetch_ads())
    user = await fetch_user(user_id)
    posts = await fetch_posts(user)
    ads = await ads_task
    return {"user": user, "posts": posts, "ads": ads}
