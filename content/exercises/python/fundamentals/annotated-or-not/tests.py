from dataclasses import fields


def test_qty_given():
    """qty can be passed"""
    assert LineItem("tea", 3).qty == 3


def test_qty_default():
    """qty defaults to 1"""
    assert LineItem("tea").qty == 1


def test_fields():
    """Only sku and qty are fields"""
    assert [f.name for f in fields(LineItem)] == ["sku", "qty"]


def test_rate_not_an_argument():
    """The tax rate cannot be passed in"""
    try:
        LineItem("tea", 2, 0.5)
        rejected = False
    except TypeError:
        rejected = True
    assert rejected == True


def test_total():
    """The total applies the shared rate"""
    assert LineItem("tea", 2).total(10.0) == 21.6
