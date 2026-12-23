def deal(cards: list, players: int) -> list:
    return [cards[i::players] for i in range(players)]
