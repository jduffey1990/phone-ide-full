from collections import OrderedDict


def touch(recent: OrderedDict, key: str) -> None:
    recent.move_to_end(key)
