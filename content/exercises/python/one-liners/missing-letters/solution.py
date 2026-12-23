from string import ascii_lowercase, punctuation


def missing_letters(text: str) -> str:
    return "".join(letter for letter in ascii_lowercase if letter not in text.lower())
