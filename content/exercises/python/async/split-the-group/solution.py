class NotFound(Exception):
    pass


async def missing_accounts(run):
    missing = []
    try:
        await run()
    except* NotFound as group:
        missing = sorted(str(e) for e in leaves(group))
    return missing


def leaves(group):
    for e in group.exceptions:
        if isinstance(e, BaseExceptionGroup):
            yield from leaves(e)
        else:
            yield e
