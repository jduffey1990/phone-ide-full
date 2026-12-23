def swapped(d: dict) -> dict:
    return {val:key for key, val in d.items()}


def passing(scores: dict[str, int], cutoff: int) -> list[str]:
    return [name for name, score in scores.items() if score >= cutoff]
