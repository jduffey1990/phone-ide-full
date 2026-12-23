import asyncio


def make_approve(answer=True):
    calls = []

    async def approve(amount):
        calls.append(amount)
        await asyncio.sleep(0)
        return answer

    return approve, calls


async def test_single_spend():
    """A single spend takes the money"""
    approve, _ = make_approve()
    wallet = Wallet(100, approve)
    assert await wallet.spend(30) is True
    assert wallet.balance == 70


async def test_not_enough():
    """A spend larger than the balance is refused without asking approval"""
    approve, calls = make_approve()
    wallet = Wallet(10, approve)
    assert await wallet.spend(30) is False
    assert calls == []


async def test_rejected():
    """A rejected approval leaves the balance alone"""
    approve, _ = make_approve(answer=False)
    wallet = Wallet(100, approve)
    assert await wallet.spend(30) is False
    assert wallet.balance == 100


async def test_concurrent_spends():
    """Two spends of 80 at once on 100: exactly one goes through"""
    approve, _ = make_approve()
    wallet = Wallet(100, approve)
    results = await asyncio.gather(wallet.spend(80), wallet.spend(80))
    assert sorted(results) == [False, True]
    assert wallet.balance == 20


async def test_many_small_spends():
    """Ten spends of 15 at once on 100: six go through"""
    approve, _ = make_approve()
    wallet = Wallet(100, approve)
    results = await asyncio.gather(*(wallet.spend(15) for _ in range(10)))
    assert results.count(True) == 6
    assert wallet.balance == 10
