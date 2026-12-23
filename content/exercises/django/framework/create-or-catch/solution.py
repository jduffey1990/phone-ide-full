class IntegrityError(Exception):
    pass


async def get_or_create_user(users, email):
    user = await users.get(email)
    if user is not None:
        return user, False
    try:
        return await users.insert(email), True
    except IntegrityError:
        return await users.get(email), False
