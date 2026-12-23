def test_thousands():
    """Commas, two decimals, padded on the left"""
    assert ledger_cell(1234.5) == "    1,234.50"


def test_negative():
    """The minus sign sits against the digits"""
    assert ledger_cell(-98765.432) == "  -98,765.43"


def test_zero():
    """Zero still shows two decimals"""
    assert ledger_cell(0) == "        0.00"


def test_exact_width():
    """A value that fills the column has no padding"""
    assert ledger_cell(1234567.891) == "1,234,567.89"


def test_width():
    """Every cell is 12 characters"""
    assert len(ledger_cell(3.0)) == 12
