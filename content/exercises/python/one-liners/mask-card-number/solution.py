def mask(card: str) -> str:
    return "*" * (len(card) - 4) + card[-4:]
