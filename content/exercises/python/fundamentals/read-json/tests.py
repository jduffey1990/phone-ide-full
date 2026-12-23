import io

ORDERS = '{\n  "store": "Harbor Tours Demo",\n  "orders": [\n    {"id": 1, "customer": "ada", "items": ["Sunset Cruise", "Box Lunch"], "total": 135.50},\n    {"id": 2, "customer": "lin", "items": ["Kayak"], "total": 30.00},\n    {"id": 3, "customer": "sam", "items": ["City Walk", "Bike", "Box Lunch"], "total": 160.00}\n  ]\n}\n'


def test_sums_all_order_totals():
    assert abs(total_revenue(io.StringIO(ORDERS)) - 325.50) < 1e-9


def test_returns_a_float():
    # JSON preserves numeric types, so the sum is a float with no conversion.
    assert isinstance(total_revenue(io.StringIO(ORDERS)), float)
