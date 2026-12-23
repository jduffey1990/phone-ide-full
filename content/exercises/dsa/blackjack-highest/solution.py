RANK = [
    "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "ten", "jack", "queen", "king",
]


def blackjack_highest(cards: list[str]) -> str:
    total = 0
    aces = 0
    highest = -1

    for card in cards:
        if card == "ace":
            aces += 1
            total += 1
            continue
        rank = RANK.index(card)
        total += min(rank + 2, 10)
        highest = max(highest, rank)

    ace_is_eleven = aces > 0 and total + 10 <= 21
    if ace_is_eleven:
        total += 10

    high_card = "ace" if ace_is_eleven or highest == -1 else RANK[highest]

    if total == 21:
        result = "blackjack"
    elif total > 21:
        result = "above"
    else:
        result = "below"
    return f"{result} {high_card}"
