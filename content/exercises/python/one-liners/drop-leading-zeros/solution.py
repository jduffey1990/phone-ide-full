def drop_leading_zeros(numbers: list[str]) -> list[str]:
    return [number.lstrip('0') for number in numbers]
