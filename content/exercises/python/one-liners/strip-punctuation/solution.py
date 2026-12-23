from string import ascii_lowercase, punctuation


def strip_punctuation(text: str) -> str:
    return text.translate(str.maketrans("", "", punctuation))
