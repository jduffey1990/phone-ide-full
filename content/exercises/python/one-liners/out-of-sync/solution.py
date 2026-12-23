def out_of_sync(local: list, remote: list) -> list:
    return sorted(set(local) ^ set(remote))
