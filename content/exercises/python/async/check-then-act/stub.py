import asyncio


class Wallet:
    def __init__(self, balance, approve):
        self.balance = balance
        self.approve = approve

    async def spend(self, amount):
        if self.balance < amount:
            return False
        if not await self.approve(amount):
            return False
        self.balance -= amount
        return True
