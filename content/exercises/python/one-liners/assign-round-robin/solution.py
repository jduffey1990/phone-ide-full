from itertools import cycle


def assign(tickets: list, agents: list) -> list:
    return list(zip(tickets, cycle(agents)))
