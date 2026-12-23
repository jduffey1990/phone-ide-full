class PriceError(Exception):
    pass


def parse_price(text: str) -> int:
    try:
        dollars, _, cents = text.removeprefix("$").partition(".")
        return int(dollars) * 100 + int(cents.ljust(2, "0"))
    except ValueError as err:
        raise PriceError(f"bad price: {text!r}") from err
