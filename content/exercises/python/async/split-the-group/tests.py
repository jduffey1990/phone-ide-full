def raising(error):
    async def run():
        if error is not None:
            raise error

    return run


async def test_nothing_missing():
    """A clean run means nothing is missing"""
    assert await missing_accounts(raising(None)) == []


async def test_collects_names():
    """Every NotFound name, sorted"""
    run = raising(ExceptionGroup("sync", [NotFound("bob"), NotFound("amy")]))
    assert await missing_accounts(run) == ["amy", "bob"]


async def test_nested_groups():
    """NotFound errors inside a nested group count too"""
    inner = ExceptionGroup("region", [NotFound("cy")])
    run = raising(ExceptionGroup("sync", [NotFound("amy"), inner]))
    assert await missing_accounts(run) == ["amy", "cy"]


async def test_other_errors_raise():
    """Other failures still raise, with the NotFound errors taken out"""
    run = raising(ExceptionGroup("sync", [NotFound("amy"), KeyError("token")]))
    try:
        await missing_accounts(run)
    except ExceptionGroup as group:
        assert [type(e).__name__ for e in group.exceptions] == ["KeyError"]
        return
    assert False, "the KeyError should still raise"
