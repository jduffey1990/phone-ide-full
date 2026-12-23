def max_profit(prices: list[int]) -> int:
    profit = 0
    mini = float("inf")
    for price in prices:
        mini = min(mini, price)
        diff = price - mini
        profit = max(diff, profit)

    return profit
