def words_in(sentence: str) -> list[str]:
    return sentence.split()


def csv_fields(row: str) -> list[str]:
    return row.split(",")


def key_and_value(line: str) -> list[str]:
    return line.split('=', 1)
