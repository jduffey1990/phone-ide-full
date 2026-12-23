def test_date_parts():
    """Pull 'YYYY-MM-DD' apart by naming the pieces in the pattern: '2024-03-10' -> {'year': '202"""
    assert date_parts("2024-03-10") == {"year": "2024", "month": "03", "day": "10"}
    assert date_parts("1999-12-31") == {"year": "1999", "month": "12", "day": "31"}
