import asyncio


class Wallet:
    def __init__(self, balance, approve):
        self.balance = balance
        self.approve = approve
        self.lock = asyncio.Lock()

    async def spend(self, amount):
        async with self.lock:
            if self.balance < amount:
                return False
            if not await self.approve(amount):
                return False
            self.balance -= amount
            return True
