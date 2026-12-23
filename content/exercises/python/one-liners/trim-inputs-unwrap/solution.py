def trim_inputs(fields: list[str]) -> list[str]:
    return [field.strip() for field in fields]


def unwrap(tokens: list[str]) -> list[str]:
    return [token.strip("*_") for token in tokens]
