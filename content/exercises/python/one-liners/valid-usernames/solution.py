def valid_usernames(names: list[str]) -> list[str]:
    return [name for name in names if name.isalnum()]
