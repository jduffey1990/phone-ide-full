def _caught(text):
    try:
        parse_price(text)
    except PriceError as e:
        return e
    return None


def test_parses():
    """Dollars and cents become cents"""
    assert (parse_price("$12.50"), parse_price("7"), parse_price("$0.5")) == (1250, 700, 50)


def test_raises_price_error():
    """Bad text raises PriceError"""
    assert type(_caught("$abc")) is PriceError


def test_cause_is_original():
    """The original ValueError is attached as the cause"""
    assert type(_caught("$abc").__cause__) is ValueError


def test_message():
    """The message names the bad text"""
    assert str(_caught("12,50")) == "bad price: '12,50'"
