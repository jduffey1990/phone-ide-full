class Fee(Money):
    def label(self):
        return f"fee {self.cents}"


def test_parse_money():
    """Money.parse reads the currency and cents"""
    m = Money.parse("USD 12.50")
    assert (type(m), m.currency, m.cents) == (Money, "USD", 1250)


def test_parse_subclass():
    """Fee.parse gives a Fee"""
    assert type(Fee.parse("USD 1.00")) is Fee


def test_subclass_methods():
    """The parsed Fee has Fee's methods"""
    assert Fee.parse("EUR 2.50").label() == "fee 250"
