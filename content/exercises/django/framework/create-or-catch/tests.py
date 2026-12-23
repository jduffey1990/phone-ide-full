import asyncio


class FakeUsers:
    """A users table with a unique email. Every call is one round trip."""

    def __init__(self):
        self.rows = []

    async def get(self, email):
        await asyncio.sleep(0)
        return next((r for r in self.rows if r["email"] == email), None)

    async def insert(self, email):
        await asyncio.sleep(0)
        if any(r["email"] == email for r in self.rows):
            raise IntegrityError(f"duplicate key value violates unique constraint: {email}")
        row = {"id": len(self.rows) + 1, "email": email}
        self.rows.append(row)
        return row


async def test_new_user():
    """A new email is created"""
    users = FakeUsers()
    user, created = await get_or_create_user(users, "ada@example.com")
    assert (user["id"], created) == (1, True)


async def test_existing_user():
    """An existing email is fetched, not created"""
    users = FakeUsers()
    await users.insert("ada@example.com")
    user, created = await get_or_create_user(users, "ada@example.com")
    assert (user["id"], created) == (1, False)


async def test_race():
    """Two requests at once: both succeed with the same user, one created"""
    users = FakeUsers()
    a, b = await asyncio.gather(
        get_or_create_user(users, "ada@example.com"),
        get_or_create_user(users, "ada@example.com"),
    )
    assert (a[0]["id"], b[0]["id"], sorted([a[1], b[1]])) == (1, 1, [False, True])
