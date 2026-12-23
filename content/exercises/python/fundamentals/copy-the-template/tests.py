def test_top_level_change():
    """Setting a top-level key does not touch the template"""
    order = new_order()
    order["customer"] = "ann"
    assert TEMPLATE["customer"] is None


def test_lines_are_independent():
    """Adding a line to one order leaves the template's lines empty"""
    order = new_order()
    order["lines"].append("tea")
    assert TEMPLATE["lines"] == []


def test_orders_do_not_share():
    """Two orders do not share nested lists"""
    a, b = new_order(), new_order()
    a["meta"]["tags"].append("gift")
    assert b["meta"]["tags"] == []
