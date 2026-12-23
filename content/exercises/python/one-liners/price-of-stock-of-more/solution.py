def price_of(prices: dict[str, float], item: str) -> float | None:
    return prices.get(item, None)


def stock_of(stock: dict[str, int], item: str) -> int:
    return stock.get(item, 0)


def count_word(counts: dict[str, int], word: str) -> None:
    counts[word] = counts.get(word, 0) + 1
